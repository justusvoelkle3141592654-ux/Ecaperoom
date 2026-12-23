/** Kleine Helfer, die alle Level gemeinsam nutzen. */
import type { Action, GameState } from './core';
export const act = (id: string, op: string, a?: any): Action => ({ t: 'puzzle', id, op, a });
export const S = (a: string[]) => (d: number) => a[Math.min(d, a.length - 1)];
export const rep = (n: number, a: Action): Action[] => Array(Math.max(0, n)).fill(a);
export const isDone = (s: GameState, i: string) => !!s.puzzles[i]?.solved;
export const guided = (s: GameState, i: string) => s.structure !== 'guided' || isDone(s, i);
export const intIn = (v: any, a: number, b: number): v is number => Number.isInteger(v) && v >= a && v <= b;
export function perms<T>(l: T[]): T[][] { return l.length < 2 ? [l] : l.flatMap((x, i) => perms([...l.slice(0, i), ...l.slice(i + 1)]).map(r => [x, ...r])); }
/** Kürzester Weg von a nach b auf einem Ring mit n Feldern, mit Vorzeichen. */
export const ringStep = (a: number, b: number, n: number) => { const k = (((b - a) % n) + n) % n; return k > n / 2 ? k - n : k; };
