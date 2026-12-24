"""Grade 9 packs for the new slots of the main path and the Additional units, which reuse no older pack. Each takes its slot's code as its id
(g9-c12, ...), so its unit file passes the code instead of a first week number."""
from g9a01 import A1   # A1 Units, conversions and significant figures (stage 4d)
from g9a06 import A6   # A6 Springs and elastic energy (stage 4d)
from g9a07 import A7   # A7 Turning forces, moments and centre of gravity (stage 4d)
from g9a08 import A8   # A8 Wheel and axle, gears, efficiency and tension (stage 4d)
from g9c12 import C12   # C12 Levers and mechanical advantage (stage 4c)
from g9c13 import C13   # C13 Pulleys and inclined planes (stage 4c)
from g9c16 import C16   # C16 Energy from the Sun: the spectrum, uneven heating and winds (stage 4c)
from g9t01 import T1   # T1 How scientists find out (stage 4e)
from g9t02 import T2   # T2 Measuring instruments (stage 4e)
from g9t03 import T3   # T3 Data and graphs (stage 4e)
from g9x01 import X1   # X1 Density (Phase 7, an Additional unit)
from g9x02 import X2   # X2 Pressure in solids and liquids (Phase 7, an Additional unit)
from g9x03 import X3   # X3 Atmospheric pressure (Phase 7, an Additional unit)
from g9x04 import X4   # X4 Floating and sinking (Phase 7, an Additional unit)
from g9x05 import X5   # X5 Momentum and impulse (Phase 7, an Additional unit)
from g9x06 import X6   # X6 Conservation of momentum (Phase 7, an Additional unit)

PACKS = [T1, T2, T3, A1, A6, A7, A8, C12, C13, C16, X1, X2, X3, X4, X5, X6]
