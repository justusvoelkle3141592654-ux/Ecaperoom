import type { Ansicht } from './view';
/** Ansicht je Level; wird erst beim Betreten geladen. */
export const ANSICHTEN: Record<number, () => Promise<Ansicht>> = {
  1: async () => (await import('./level1')).Level1,
  2: async () => (await import('./level2')).Level2,
  3: async () => (await import('./level3')).Level3,
  4: async () => (await import('./level4')).Level4,
  5: async () => (await import('./level5')).Level5,
};
