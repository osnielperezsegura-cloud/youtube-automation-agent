"""Rename retries (cinecode #5). Standard library only; needs Node.js, no Chrome.

Windows holds a fresh file for a moment (virus scanner, indexer), so the
`.part` -> target rename in capture.mjs can fail with EBUSY/EPERM/EACCES
even though the file is fine. The helpers retry briefly instead of failing
the render. A live lock cannot be made on Linux, so these tests run the
helpers exactly as shipped in capture.mjs, with the filesystem stubbed:
the function source is extracted from the file and pasted into a Node
harness that counts calls and records the sleeps.
"""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
NODE = os.environ.get("CINECODE_NODE") or shutil.which("node")
SCRIPT = ROOT / "scripts" / "capture.mjs"


def extract_function(source, name):
    """The `[async] function <name> ... { ... }` block, by brace matching."""
    start = source.index(f"function {name}")
    if source[start - 6:start] == "async ":
        start -= 6
    brace = source.index("{", start)
    depth, i = 0, brace
    while True:
        ch = source[i]
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return source[start:i + 1]
        i += 1


def run_harness(source, harness):
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "harness.mjs"
        path.write_text(source + "\n" + harness, encoding="utf-8")
        result = subprocess.run([NODE, str(path)], capture_output=True, text=True, timeout=30)
    return result


@unittest.skipUnless(NODE, "Node.js is required")
class RenameRetry(unittest.TestCase):
    def test_async_helper_retries_transient_lock_then_gives_up(self):
        fn = extract_function(SCRIPT.read_text(encoding="utf-8"), "renameWithRetry")
        harness = """
import assert from 'node:assert';
let calls = 0; const delays = [];
const err = (code) => { const e = new Error(code); e.code = code; return e; };
let failTimes = 2, failCode = 'EBUSY';
const renameSync = (a, b) => { calls++; if (calls <= failTimes) throw err(failCode); };
const sleep = async (ms) => { delays.push(ms); };
""" + fn + """
// a lock held for two tries, then success
await renameWithRetry('a.part', 'a');
assert.equal(calls, 3);
assert.deepEqual(delays, [250, 250]);
// a lock that never clears: 21 attempts, then the error
calls = 0; delays.length = 0; failTimes = 100;
await assert.rejects(renameWithRetry('a.part', 'a'), (e) => e.code === 'EBUSY');
assert.equal(calls, 21);
assert.equal(delays.length, 20);
// a real error is not retried
calls = 0; delays.length = 0; failCode = 'ENOENT';
await assert.rejects(renameWithRetry('a.part', 'a'), (e) => e.code === 'ENOENT');
assert.equal(calls, 1);
assert.equal(delays.length, 0);
// EPERM and EACCES are retried like EBUSY
for (const code of ['EPERM', 'EACCES']) {
  calls = 0; delays.length = 0; failTimes = 1; failCode = code;
  await renameWithRetry('a.part', 'a');
  assert.equal(calls, 2);
}
console.log('renameWithRetry: ok');
"""
        result = run_harness("", harness)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("renameWithRetry: ok", result.stdout)

    def test_sync_helper_retries_briefly_then_gives_up(self):
        fn = extract_function(SCRIPT.read_text(encoding="utf-8"), "renameSyncWithRetry")
        harness = """
import assert from 'node:assert';
let calls = 0; const delays = [];
const err = (code) => { const e = new Error(code); e.code = code; return e; };
let failTimes = 2, failCode = 'EBUSY';
const renameSync = (a, b) => { calls++; if (calls <= failTimes) throw err(failCode); };
const Atomics = { wait: (arr, i, v, ms) => { delays.push(ms); return 'ok'; } };
""" + fn + """
// a lock held for two tries, then success
renameSyncWithRetry('a.part', 'a');
assert.equal(calls, 3);
assert.deepEqual(delays, [100, 100]);
// a lock that never clears: 6 attempts, then the error (short budget: the
// status writer runs on the signal path and must not stall the render)
calls = 0; delays.length = 0; failTimes = 100;
assert.throws(() => renameSyncWithRetry('a.part', 'a'), (e) => e.code === 'EBUSY');
assert.equal(calls, 6);
assert.equal(delays.length, 5);
// a real error is not retried
calls = 0; delays.length = 0; failCode = 'ENOENT';
assert.throws(() => renameSyncWithRetry('a.part', 'a'), (e) => e.code === 'ENOENT');
assert.equal(calls, 1);
assert.equal(delays.length, 0);
console.log('renameSyncWithRetry: ok');
"""
        result = run_harness("", harness)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("renameSyncWithRetry: ok", result.stdout)

    def test_every_rename_goes_through_a_retry_helper(self):
        source = SCRIPT.read_text(encoding="utf-8")
        # the only bare renameSync calls are the two inside the helpers
        self.assertEqual(source.count("renameSync("), 2)
        self.assertEqual(source.count("await renameWithRetry(file + '.part', file);"), 2)
        self.assertIn("renameSyncWithRetry(statusFile + '.part', statusFile);", source)


if __name__ == "__main__":
    unittest.main()
