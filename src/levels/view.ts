import type { GameState, Action, Ev } from '../../shared/core';
import type { World } from '../engine/world';
import type { C2 } from '../draw';
export interface Hit { label: string; act: () => void; view?: string; near?: number; far?: boolean; off?: boolean }
/** Was ein Level von der Spielsteuerung braucht. */
export interface Host { do(a: Action): void; say(t: string): void; read(doc: string): void; show(title: string, text: string, draw?: (g: C2, w: number, h: number) => void): void; choose(title: string, opts: { label: string; act: () => void }[], empty?: string, accept?: (item: string) => boolean, use?: (item: string) => void): void; grab(n: string): void; leave(): void; /** Letzte Entscheidung am Kern (Level 5). */ ende?(): void; others(): { x: number; z: number }[] }
export interface LevelView { build(): void; start(): { x: number; z: number; yaw: number }; sync(s: GameState, snap: boolean): void; hit(n: string, s: GameState, close: string | null, uv?: [number, number]): Hit | null; alt(n: string, s: GameState): Action | null; hold(n: string): Action | null; event(e: Ev, s: GameState): void; frame(dt: number, s: GameState): void; lit(s: GameState): boolean; /** Schlussbild zu einem Ende, null beendet es. */ endbild?(v: string | null): void }
export type Ansicht = new (w: World, h: Host) => LevelView;
