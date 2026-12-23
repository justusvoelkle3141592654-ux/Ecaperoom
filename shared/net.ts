import type { Action, Ev, GameState, NewOpts } from './core';
export interface PlayerInfo { id: string; name: string; ready: boolean; online: boolean; host: boolean; col: number }
export interface RoomInfo { code: string; players: PlayerInfo[]; started: boolean; opts: NewOpts; urls: string[] }
export type ClientMsg = { k: 'create'; name: string; opts: NewOpts; save?: GameState } | { k: 'join'; code: string; name: string; token?: string } | { k: 'ready'; v: boolean } | { k: 'opts'; opts: NewOpts } | { k: 'start' } | { k: 'act'; a: Action } | { k: 'pos'; p: number[] } | { k: 'chat'; text: string } | { k: 'ping'; p: number[]; kind: string } | { k: 'leave' } | { k: 'hb'; t: number };
export type ServerMsg = { k: 'you'; id: string; token: string; code: string } | { k: 'room'; r: RoomInfo } | { k: 'state'; s: GameState; ev: Ev[]; by: string; full?: boolean } | { k: 'pos'; id: string; p: number[] } | { k: 'chat'; id: string; name: string; text: string } | { k: 'ping'; id: string; p: number[]; kind: string } | { k: 'clock'; e: number; l: number } | { k: 'vote'; what: string; n: number; of: number; mine: boolean } | { k: 'err'; text: string; fatal?: boolean } | { k: 'hb'; t: number };
export const COLORS = ['#e8b75a', '#5fc6c9', '#d98a6a', '#a6c46a'];
export const cleanName = (n: unknown) => String(n ?? '').replace(/[\u0000-\u001f<>]/g, '').trim().slice(0, 18) || 'Gast';
