import React from 'react';
import {registerRoot, Composition, AbsoluteFill, useCurrentFrame, spring, interpolate} from 'remotion';
import '@fontsource/montserrat/500.css';
import '@fontsource/montserrat/700.css';
import '@fontsource/montserrat/900.css';
import '@fontsource/playfair-display/500-italic.css';
import data from './slides.json';

const W = 1080, H = 1350, FPS = 30, DUR = 180;
const GOLD = '#FFD36E', CREAM = '#FFF6E6';
const sans = 'Montserrat, sans-serif';

const useIn = (delay) => spring({frame: useCurrentFrame() - delay, fps: FPS, config: {damping: 14}});
const Rise = ({delay = 0, y = 50, style, children}) => {
  const p = useIn(delay);
  return <div style={{opacity: p, transform: `translateY(${(1 - p) * y}px)`, ...style}}>{children}</div>;
};

// Fondo nocturno con luz que respira y particulas. Periodo = DUR, asi el video hace bucle.
const Bg = ({tint}) => {
  const f = useCurrentFrame();
  const t = (f / DUR) * Math.PI * 2;
  return (
    <AbsoluteFill style={{background: 'linear-gradient(180deg,#0B1026 0%,#1A1440 60%,#2A1A3E 100%)'}}>
      <AbsoluteFill style={{background: `radial-gradient(circle at 50% ${28 + Math.sin(t) * 3}%, ${tint}55 0%, transparent 52%)`}} />
      <svg width={W} height={H} style={{position: 'absolute'}}>
        {Array.from({length: 46}, (_, i) => {
          const x = (i * 263) % W, base = (i * 397) % H;
          const y = (base - (f / DUR) * H * (i % 3 === 0 ? 1 : 0) + H) % H;
          return <circle key={i} cx={x + Math.sin(t + i) * 8} cy={y} r={1.5 + (i % 4)} fill={GOLD}
            opacity={0.18 + 0.3 * (0.5 + 0.5 * Math.sin(t * 2 + i))} />;
        })}
      </svg>
    </AbsoluteFill>
  );
};

// Hilo dorado: sale por la derecha y entra por la izquierda a la misma altura (continuidad al deslizar).
const Thread = ({index, total}) => {
  const f = useCurrentFrame();
  const y = 1150;
  const d = index === 0 ? `M 90 ${y} C 400 ${y - 90}, 700 ${y + 90}, 1080 ${y}`
    : index === total - 1 ? `M 0 ${y} C 200 ${y - 80}, 400 ${y + 70}, 540 ${y}`
    : `M 0 ${y} C 320 ${y - 90}, 760 ${y + 90}, 1080 ${y}`;
  const p = interpolate(f, [4, 50], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const dot = (f % 60) / 60;
  return (
    <svg width={W} height={H} style={{position: 'absolute'}}>
      <path d={d} pathLength="1" fill="none" stroke={GOLD} strokeWidth="5" strokeLinecap="round" strokeDasharray={`${p} 1`} opacity="0.75" />
      {p >= 1 && <path d={d} pathLength="1" fill="none" stroke="#fff" strokeWidth="12" strokeLinecap="round" strokeDasharray="0.001 1" strokeDashoffset={-dot} />}
    </svg>
  );
};

// Iconos animados dibujados en codigo (240x240)
const Icon = ({name}) => {
  const f = useCurrentFrame();
  const t = (f / 60) * Math.PI * 2;
  const s = {fill: 'none', stroke: GOLD, strokeWidth: 9, strokeLinecap: 'round', strokeLinejoin: 'round'};
  const drop = (x, o) => { const p = ((f + o) % 45) / 45; return <line key={x} x1={x} y1={150 + p * 50} x2={x - 8} y2={172 + p * 50} {...s} opacity={1 - p} />; };
  const cloud = 'M60 135 C20 135 20 80 65 82 C70 35 150 30 162 78 C215 68 225 135 180 135 Z';
  return (
    <svg width="270" height="270" viewBox="0 0 240 240" style={{overflow: 'visible'}}>
      {name === 'escudo' && <g>
        <path d="M120 25 L195 55 V115 C195 165 162 198 120 215 C78 198 45 165 45 115 V55 Z" {...s} />
        <path d="M120 75 V160 M88 105 H152" {...s} />
        {[0, 30].map((o) => { const p = ((f + o) % 60) / 60; return <circle key={o} cx="120" cy="118" r={95 + p * 60} {...s} strokeWidth="4" opacity={(1 - p) * 0.6} />; })}
      </g>}
      {name === 'luna' && <g transform={`translate(0 ${Math.sin(t) * 8})`}>
        <path d="M150 35 C80 40 50 130 105 180 C135 207 180 200 200 180 C130 185 95 100 150 35 Z" {...s} />
        {[[185, 60], [210, 115], [55, 50]].map(([x, y], i) => <path key={i} d={`M${x} ${y - 14} V${y + 14} M${x - 14} ${y} H${x + 14}`} {...s} strokeWidth="6" opacity={0.4 + 0.6 * Math.abs(Math.sin(t + i * 1.7))} />)}
      </g>}
      {name === 'nube' && <g><path d={cloud} {...s} />{[75, 115, 155].map((x, i) => drop(x, i * 15))}</g>}
      {name === 'corazon' && <g transform={`translate(120 120) scale(${1 + 0.07 * Math.max(0, Math.sin(t * 2))}) translate(-120 -120)`}>
        <path d="M120 200 C40 150 25 105 45 70 C68 35 108 45 120 80 C132 45 172 35 195 70 C215 105 200 150 120 200 Z" {...s} />
        <path d="M120 85 L105 115 L132 135 L115 165" {...s} strokeWidth="7" />
      </g>}
      {name === 'camino' && <g>
        <path d="M45 215 L100 90 M195 215 L140 90" {...s} />
        <path d="M120 215 V95" {...s} strokeDasharray="22 26" strokeDashoffset={f * 1.6} />
        <circle cx="120" cy="55" r="24" {...s} />
        {Array.from({length: 7}, (_, i) => { const a = Math.PI + (i / 6) * Math.PI; return <line key={i} x1={120 + Math.cos(a) * 38} y1={55 + Math.sin(a) * 38} x2={120 + Math.cos(a) * (52 + Math.sin(t + i) * 8)} y2={55 + Math.sin(a) * (52 + Math.sin(t + i) * 8)} {...s} strokeWidth="6" />; })}
      </g>}
    </svg>
  );
};

const Swipe = () => {
  const f = useCurrentFrame();
  const x = Math.sin((f / 30) * Math.PI * 2) * 12;
  return (
    <div style={{position: 'absolute', right: 70, bottom: 62, display: 'flex', alignItems: 'center', gap: 14, color: CREAM, font: `700 32px ${sans}`}}>
      Desliza
      <svg width="70" height="40" style={{transform: `translateX(${x}px)`}}><path d="M4 20 H60 M42 5 L62 20 L42 35" fill="none" stroke={GOLD} strokeWidth="7" strokeLinecap="round" strokeLinejoin="round" /></svg>
    </div>
  );
};

const Cover = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{alignItems: 'center', textAlign: 'center', paddingTop: 120, color: CREAM, fontFamily: sans}}>
      <div style={{background: GOLD, color: '#1A1440', font: `900 34px ${sans}`, padding: '14px 34px', borderRadius: 40, letterSpacing: 3, transform: `scale(${1 + 0.04 * Math.sin((f / 45) * Math.PI * 2)})`}}>GUÁRDALO PARA DESPUÉS</div>
      <div style={{font: `900 118px/1.04 ${sans}`, marginTop: 50}}>ABRE ESTO<br />CUANDO YA<br /><span style={{color: GOLD}}>NO PUEDAS<br />MÁS</span></div>
      <div style={{display: 'flex', flexWrap: 'wrap', justifyContent: 'center', gap: 18, width: 900, marginTop: 55}}>
        {['miedo', 'cansancio', 'ansiedad', 'tristeza', 'sin rumbo'].map((c, i) => {
          const on = Math.floor(f / 36) % 5 === i;
          return <div key={c} style={{font: `700 36px ${sans}`, padding: '14px 32px', borderRadius: 40, border: `3px solid ${GOLD}`, background: on ? GOLD : 'rgba(255,255,255,.06)', color: on ? '#1A1440' : CREAM, transform: `scale(${on ? 1.09 : 1})`}}>{c}</div>;
        })}
      </div>
    </AbsoluteFill>
  );
};

const Verse = ({s}) => (
  <AbsoluteFill style={{alignItems: 'center', textAlign: 'center', padding: '130px 80px 0', color: CREAM, fontFamily: sans}}>
    <Rise delay={0} y={20} style={{font: `700 40px ${sans}`, opacity: 0.9}}>Cuando sientas</Rise>
    <Rise delay={5} style={{font: `900 ${s.size || 112}px/1.1 ${sans}`, color: GOLD, whiteSpace: 'pre-line'}}>{s.feeling}</Rise>
    <Rise delay={12} style={{marginTop: 25, height: 270}}><Icon name={s.icon} /></Rise>
    <Rise delay={22} style={{marginTop: 40, background: CREAM, color: '#1A1440', borderRadius: 36, padding: '42px 48px', width: 920, boxSizing: 'border-box', boxShadow: '0 25px 60px rgba(0,0,0,.45)'}}>
      <div style={{font: "italic 500 48px/1.32 'Playfair Display', serif"}}>«{s.verse}»</div>
      <div style={{font: `900 32px ${sans}`, color: '#8A5A00', marginTop: 20}}>{s.ref}</div>
    </Rise>
    <Rise delay={45} style={{font: `700 38px/1.35 ${sans}`, marginTop: 34, width: 880}}>{s.action}</Rise>
  </AbsoluteFill>
);

const Cta = () => {
  const f = useCurrentFrame();
  const item = (d, icon, title, sub) => (
    <Rise delay={d} style={{display: 'flex', alignItems: 'center', gap: 30, width: 860, background: 'rgba(255,255,255,.09)', border: '2px solid rgba(255,211,110,.5)', borderRadius: 30, padding: '24px 36px', marginTop: 24, textAlign: 'left'}}>
      <svg width="60" height="60" viewBox="0 0 60 60" style={{transform: `scale(${1 + 0.12 * Math.max(0, Math.sin(((f - d) / 30) * Math.PI))})`}}><path d={icon} fill="none" stroke={GOLD} strokeWidth="5" strokeLinejoin="round" strokeLinecap="round" /></svg>
      <div><div style={{font: `900 40px ${sans}`}}>{title}</div><div style={{font: `500 30px ${sans}`, opacity: 0.85, marginTop: 4}}>{sub}</div></div>
    </Rise>
  );
  return (
    <AbsoluteFill style={{alignItems: 'center', textAlign: 'center', paddingTop: 130, color: CREAM, fontFamily: sans}}>
      <Rise delay={0} style={{font: `900 92px/1.1 ${sans}`}}>No estás<br /><span style={{color: GOLD}}>solo ni sola</span></Rise>
      <div style={{height: 40}} />
      {item(12, 'M14 6 H46 V54 L30 40 L14 54 Z', 'Guárdalo', 'para el día que lo necesites')}
      {item(20, 'M6 28 L54 8 L40 52 L28 34 Z M28 34 L54 8', 'Envíalo', 'a alguien que hoy no puede más')}
      {item(28, 'M8 10 H52 V42 H28 L14 52 V42 H8 Z', 'Comenta AMÉN', '¿cuál necesitabas hoy?')}
      <Rise delay={45} style={{font: `700 38px ${sans}`, marginTop: 45, color: GOLD}}>Sígueme · @osnielps</Rise>
    </AbsoluteFill>
  );
};

const Slide = ({index}) => {
  const total = data.length + 2;
  const s = data[index - 1];
  return (
    <AbsoluteFill>
      <Bg tint={s ? s.tint : '#FFB347'} />
      <Thread index={index} total={total} />
      {index === 0 ? <Cover /> : index === total - 1 ? <Cta /> : <Verse s={s} />}
      <div style={{position: 'absolute', top: 45, right: 60, font: `700 30px ${sans}`, color: CREAM, opacity: 0.75}}>{index + 1}/{total}</div>
      <div style={{position: 'absolute', left: 70, bottom: 66, font: `700 30px ${sans}`, color: CREAM, opacity: 0.75}}>@osnielps</div>
      {index < total - 1 && <Swipe />}
    </AbsoluteFill>
  );
};

registerRoot(() => (
  <>
    {Array.from({length: data.length + 2}, (_, i) => (
      <Composition key={i} id={`slide-${i + 1}`} component={Slide} defaultProps={{index: i}} width={W} height={H} fps={FPS} durationInFrames={DUR} />
    ))}
  </>
));
