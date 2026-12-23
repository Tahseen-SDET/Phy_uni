// The second part of the app: the later animations, and the experiment tools and descriptions every animation has. On
// the hosted site it is its own file, fetched just after start-up or when an animation is first needed (main.js,
// ensureLate), so it doesn't count towards the start-up budget. In the single file it follows the app.
import * as stage4 from './stage4.js';
import { graphs } from './graphs.js';
import * as five from './scenes5.js';
import { wide } from './frame.js';
import { mountTools, simFrame } from './tools.js';
import { SAY } from './describe.js';
import { TRACES } from './traces.js';

const { slope, string, lift, pushbox, motor, gravity, cannon, sign, ripple } = five;
const scenes = { graphs, slope, string, lift, pushbox, motor, gravity, cannon, sign, ripple };
for (const [sim, draw] of Object.entries(stage4)) scenes[sim] = (canvas, t) => { const g = wide(canvas, sim); if (g) draw(g, t, sim); };
window.PU_SCENES = scenes;
if (window.PU) { Object.assign(PU, { mountTools, simFrame, simSay: SAY, simTraces: TRACES }); if (PU.lateReady) PU.lateReady(); }
