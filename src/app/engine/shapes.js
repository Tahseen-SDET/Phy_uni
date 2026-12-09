// Graph shapes offered in "sketch the graph" problems (SVG path in an 80x60 box).
export const SHAPES = {
  'rising-line': 'M8 52 L72 8', 'falling-line': 'M8 8 L72 52', 'flat': 'M8 30 L72 30',
  'rising-curve-up': 'M8 52 Q56 50 72 8', 'rising-curve-down': 'M8 52 Q16 10 72 8', 'falling-curve': 'M8 8 Q14 50 72 52',
  'hump': 'M8 52 Q40 -20 72 52', 'valley': 'M8 8 Q40 80 72 8', 'through-origin': 'M8 52 L72 8', 'step': 'M8 46 L36 46 L36 16 L72 16'
};
export const SHAPE_NAME = { 'rising-line': 'Straight line, rising', 'falling-line': 'Straight line, falling', 'flat': 'Flat line', 'rising-curve-up': 'Rising, getting steeper', 'rising-curve-down': 'Rising, levelling off', 'falling-curve': 'Falling, levelling off', 'hump': 'Up then down', 'valley': 'Down then up', 'through-origin': 'Straight line through the origin', 'step': 'A sudden step' };
