"use client";

import Image from "next/image";
import { type CSSProperties, type RefObject, useEffect, useRef, useState } from "react";

export type VideoTile = {
  /** Chemin sans extension : `${src}.mp4` (vidéo) et `${src}.jpg` (affiche). */
  src: string;
  title: string;
  meta?: string;
};

/**
 * Tuiles de vrais plans vidéo (accueil : « À l'atelier » ; Réalisations : bagues
 * en mouvement). Rien ne se charge avant que la grille approche de l'écran
 * (preload="none" + affiches légères) ; les vidéos jouent seulement quand elles
 * sont visibles, jamais avec « moins de mouvement », et un bouton les met toutes
 * en pause (WCAG 2.2.2). Muettes et décoratives : la légende porte le sens.
 */
export default function VideoTiles({
  items,
  numbered = false,
  columns = 4,
  pauseLabel,
  playLabel,
}: {
  items: VideoTile[];
  numbered?: boolean;
  columns?: 3 | 4;
  pauseLabel: string;
  playLabel: string;
}) {
  const wrap = useRef<HTMLDivElement>(null);
  const { reduce, userPaused, setUserPaused } = useLoopPlayback(wrap);

  return (
    <>
      <div ref={wrap} className={`bj-vtiles ${columns === 3 ? "bj-vtiles-3" : ""}`}>
        {items.map((s, i) => (
          <figure key={s.src} className="bj-reveal bj-vtile" style={{ ["--bj-delay" as string]: `${i * 90}ms` }}>
            <video
              muted
              loop
              playsInline
              preload="none"
              disablePictureInPicture
              aria-hidden="true"
              tabIndex={-1}
              poster={`${s.src}.jpg`}
              className="absolute inset-0 h-full w-full object-cover"
            >
              <source src={`${s.src}.mp4`} type="video/mp4" />
            </video>
            <figcaption className={`bj-vtile-cap ${numbered ? "bj-vtile-cap-num" : ""}`}>
              {numbered && (
                <span className="bj-serif text-beto-gold-light" style={{ fontSize: 22, lineHeight: 1 }}>
                  {String(i + 1).padStart(2, "0")}
                </span>
              )}
              <span className="bj-vtile-title text-beto-offwhite">{s.title}</span>
              {s.meta && <span className="bj-vtile-meta text-beto-stone">{s.meta}</span>}
            </figcaption>
          </figure>
        ))}
      </div>
      {!reduce && (
        <div className="mt-7 flex justify-end">
          <button type="button" className="bj-vtiles-toggle" aria-pressed={userPaused} onClick={() => setUserPaused((p) => !p)}>
            <PlayPauseIcon paused={userPaused} />
            <span>{userPaused ? playLabel : pauseLabel}</span>
          </button>
        </div>
      )}
    </>
  );
}

/**
 * Lecture des vidéos d'un bloc : chaque vidéo se charge et joue seulement quand elle est à l'écran,
 * jamais avec « moins de mouvement », et le bouton met tout le bloc en pause.
 */
function useLoopPlayback(ref: RefObject<HTMLElement | null>) {
  const [userPaused, setUserPaused] = useState(false);
  const [reduce, setReduce] = useState(false);
  const blocked = useRef(false);
  const apply = useRef<() => void>(() => {});

  useEffect(() => {
    const mq = window.matchMedia?.("(prefers-reduced-motion: reduce)");
    if (!mq) return;
    const sync = () => setReduce(mq.matches);
    sync();
    mq.addEventListener?.("change", sync);
    return () => mq.removeEventListener?.("change", sync);
  }, []);

  useEffect(() => {
    const el = ref.current;
    if (!el || typeof IntersectionObserver === "undefined") return;
    const videos = Array.from(el.querySelectorAll("video"));
    const visible = new Set<HTMLVideoElement>();
    apply.current = () =>
      videos.forEach((v) => {
        v.muted = true;
        if (visible.has(v) && !blocked.current) v.play().catch(() => {});
        else v.pause();
      });
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((e) => {
          const v = e.target as HTMLVideoElement;
          if (e.isIntersecting) visible.add(v);
          else visible.delete(v);
        });
        apply.current();
      },
      { rootMargin: "120px 0px", threshold: 0.15 },
    );
    videos.forEach((v) => io.observe(v));
    return () => io.disconnect();
  }, [ref]);

  useEffect(() => {
    blocked.current = userPaused || reduce;
    apply.current();
  }, [userPaused, reduce]);

  return { reduce, userPaused, setUserPaused };
}

function PlayPauseIcon({ paused }: { paused: boolean }) {
  return paused ? (
    <svg aria-hidden="true" width="12" height="12" viewBox="0 0 14 14" fill="currentColor">
      <path d="M4 2.2v9.6L11.6 7z" />
    </svg>
  ) : (
    <svg aria-hidden="true" width="12" height="12" viewBox="0 0 14 14" fill="none" stroke="currentColor" strokeWidth="1.5">
      <path d="M4.5 2.5v9M9.5 2.5v9" />
    </svg>
  );
}

/** Une seule vraie vidéo en boucle (page Processus), avec son bouton pause. */
export function LoopVideo({
  src,
  label,
  pauseLabel,
  playLabel,
  className = "",
  style,
}: {
  src: string;
  label: string;
  pauseLabel: string;
  playLabel: string;
  className?: string;
  style?: CSSProperties;
}) {
  const wrap = useRef<HTMLDivElement>(null);
  const { reduce, userPaused, setUserPaused } = useLoopPlayback(wrap);
  return (
    <div ref={wrap} className={`relative overflow-hidden bg-beto-ink ${className}`} style={style}>
      <video
        muted
        loop
        playsInline
        preload="none"
        disablePictureInPicture
        aria-label={label}
        poster={`${src}.jpg`}
        className="absolute inset-0 h-full w-full object-cover"
      >
        <source src={`${src}.mp4`} type="video/mp4" />
      </video>
      {!reduce && (
        <button
          type="button"
          className="bj-hero-toggle"
          aria-pressed={userPaused}
          aria-label={userPaused ? playLabel : pauseLabel}
          onClick={() => setUserPaused((p) => !p)}
        >
          <PlayPauseIcon paused={userPaused} />
        </button>
      )}
    </div>
  );
}

/**
 * En-tête : l'image (première image de la vidéo, chargée en priorité) reste la vraie image de la page,
 * puis la vidéo en boucle apparaît en fondu par-dessus quand elle joue. Sans « moins de mouvement ».
 */
export function HeroLoop({
  src,
  alt,
  sizes,
  pauseLabel,
  playLabel,
  className = "",
  style,
}: {
  src: string;
  alt: string;
  sizes: string;
  pauseLabel: string;
  playLabel: string;
  className?: string;
  style?: CSSProperties;
}) {
  const wrap = useRef<HTMLDivElement>(null);
  const [ready, setReady] = useState(false);
  const { reduce, userPaused, setUserPaused } = useLoopPlayback(wrap);
  return (
    <div ref={wrap} className={`relative overflow-hidden bg-beto-ink ${className}`} style={style}>
      <Image src={`${src}.jpg`} alt={alt} fill priority sizes={sizes} className="object-cover" />
      <video
        muted
        loop
        playsInline
        preload="none"
        disablePictureInPicture
        aria-hidden="true"
        tabIndex={-1}
        onPlaying={() => setReady(true)}
        className="absolute inset-0 h-full w-full object-cover transition-opacity duration-700"
        style={{ opacity: ready ? 1 : 0 }}
      >
        <source src={`${src}.mp4`} type="video/mp4" />
      </video>
      {!reduce && (
        <button
          type="button"
          className="bj-hero-toggle"
          aria-pressed={userPaused}
          aria-label={userPaused ? playLabel : pauseLabel}
          onClick={() => setUserPaused((p) => !p)}
        >
          <PlayPauseIcon paused={userPaused} />
        </button>
      )}
    </div>
  );
}
