import json
N = [
 # id, name, category, band
 ("math.arith","Arithmetic and fractions","Mathematics","g4"),("math.ratio","Ratio and proportion","Mathematics","g6"),
 ("math.graphs","Plotting and reading graphs","Mathematics","g6"),("math.algebra","Rearranging equations","Mathematics","g7"),
 ("math.sci-notation","Powers of ten and scientific notation","Mathematics","g7"),("math.sqrt","Squares and square roots","Mathematics","g7"),
 ("math.gradient","Gradient and area under a graph","Mathematics","g8"),("math.pythag","Pythagoras' theorem","Mathematics","g8"),
 ("math.trig","Right-angle trigonometry","Mathematics","g9"),("math.calculus","Differentiation and integration","Mathematics","g11"),
 ("meth.fair-test","Fair tests and variables","Scientific methods","g5"),("meth.units","SI units and conversions","Scientific methods","g6"),
 ("meth.measure","Measurement and uncertainty","Scientific methods","g7"),("meth.report","Writing a practical report","Scientific methods","g8"),
 ("meth.errors","Error propagation","Scientific methods","g9"),("meth.vector-diagrams","Vector diagrams and scale drawing","Scientific methods","g9"),
 ("prac.investigation","Planning and running an investigation","Scientific methods","g9"),("prac.graph-analysis","Analysing experimental data with graphs","Scientific methods","g9"),
 ("kin.distance","Distance and displacement","Motion","g7"),("kin.speed","Speed and velocity","Motion","g7"),("kin.accel","Acceleration","Motion","g8"),
 ("kin.vectors","Scalars and vectors","Motion","g9"),("kin.suvat","Equations of uniform acceleration","Motion","g9"),("kin.graphs","Motion graphs","Motion","g9"),
 ("kin.relative","Relative motion","Motion","g9"),("kin.freefall","Free fall","Motion","g9"),("kin.projectile","Projectile motion","Motion","g11"),
 ("dyn.force","Forces as pushes and pulls","Forces","g3"),("dyn.balanced","Balanced and unbalanced forces","Forces","g6"),("dyn.mass-weight","Mass and weight","Forces","g7"),
 ("dyn.newton1","Newton's first law and inertia","Forces","g8"),("dyn.newton2","Newton's second law","Forces","g9"),("dyn.newton3","Newton's third law","Forces","g9"),
 ("dyn.fbd","Free-body diagrams","Forces","g9"),("dyn.friction","Friction","Forces","g9"),("dyn.circular","Circular motion and centripetal force","Forces","g9"),
 ("dyn.momentum","Momentum and impulse","Forces","g10"),("dyn.rotation","Torque and rotation","Forces","g11"),
 ("en.forms","Energy stores and transfers","Energy","g6"),("en.work","Work done by a force","Energy","g9"),("en.kinetic","Kinetic energy","Energy","g9"),
 ("en.potential","Gravitational potential energy","Energy","g9"),("en.elastic","Elastic potential energy","Energy","g9"),("en.conservation","Conservation of mechanical energy","Energy","g9"),
 ("en.power","Power","Energy","g9"),("en.efficiency","Efficiency","Energy","g9"),
 ("grav.law","Newton's law of gravitation","Gravitation","g9"),("grav.field","Gravitational field strength and weight","Gravitation","g9"),
 ("grav.orbits","Satellite orbits","Gravitation","g9"),("grav.escape","Escape velocity","Gravitation","g9"),("grav.kepler","Kepler's laws","Gravitation","g11"),
 ("fl.density","Density","Fluids","g7"),("fl.pressure","Pressure","Fluids","g8"),("fl.hydrostatic","Pressure in liquids","Fluids","g9"),
 ("fl.pascal","Pascal's law and hydraulics","Fluids","g9"),("fl.buoyancy","Archimedes' principle and buoyancy","Fluids","g9"),
 ("fl.continuity","Flow and the continuity equation","Fluids","g9"),("fl.viscosity","Viscosity and drag","Fluids","g9"),("fl.bernoulli","Bernoulli's principle","Fluids","g11"),
 ("osc.periodic","Periodic motion: period and frequency","Oscillations and waves","g8"),("osc.shm","Simple harmonic motion","Oscillations and waves","g9"),
 ("osc.resonance","Resonance","Oscillations and waves","g9"),("wave.basics","Wave properties","Oscillations and waves","g8"),
 ("wave.speed","The wave equation v = fλ","Oscillations and waves","g9"),("snd.nature","Sound as a longitudinal wave","Oscillations and waves","g8"),
 ("snd.characteristics","Pitch, loudness and quality","Oscillations and waves","g9"),("snd.echo","Echoes and reflection of sound","Oscillations and waves","g9"),
 ("wave.standing","Standing waves","Oscillations and waves","g11"),("wave.doppler","Doppler effect","Oscillations and waves","g11"),
 ("th.temperature","Temperature and thermometers","Thermal physics","g6"),("th.particles","Particle model of matter","Thermal physics","g7"),
 ("th.heat","Heat as energy transfer","Thermal physics","g7"),("th.transfer","Conduction, convection and radiation","Thermal physics","g8"),
 ("th.shc","Specific heat capacity","Thermal physics","g9"),("th.latent","Latent heat and change of state","Thermal physics","g9"),
 ("th.expansion","Thermal expansion","Thermal physics","g9"),("th.mixing","Heat exchange and thermal equilibrium","Thermal physics","g9"),
 ("th.first-law","First law of thermodynamics","Thermal physics","g11"),
 ("opt.rays","Light travels in straight lines","Light","g5"),("opt.reflection","Reflection and plane mirrors","Light","g7"),
 ("opt.refraction","Refraction and Snell's law","Light","g9"),("opt.lenses","Lenses and images","Light","g9"),("opt.tir","Total internal reflection","Light","g10"),
 ("el.charge","Electric charge","Electricity","g8"),("el.field","Electric fields and Coulomb's law","Electricity","g9"),
 ("el.current","Current as a flow of charge","Electricity","g8"),("el.pd","Potential difference","Electricity","g8"),
 ("el.resistance","Resistance and Ohm's law","Electricity","g9"),("el.series-parallel","Series and parallel circuits","Electricity","g10"),
 ("el.energy","Electrical energy and power","Electricity","g9"),("el.cost","Paying for electricity (kWh)","Electricity","g9"),
 ("em.magnetism","Magnetic fields","Electricity","g8"),("em.induction","Electromagnetic induction","Electricity","g10"),
 ("ug.vector-calc","Vector calculus","University","ug1"),("ug.ode","Differential equations","University","ug1"),
 ("ug.lagrangian","Lagrangian mechanics","University","ug1"),("ug.thermo","Thermodynamic potentials","University","ug1"),("ug.maxwell","Maxwell's equations","University","ug2"),
]
E = """math.arith>math.ratio math.ratio>math.algebra math.arith>math.sci-notation math.arith>math.sqrt math.graphs>math.gradient math.sqrt>math.pythag
math.pythag>math.trig math.algebra>math.trig math.gradient>math.calculus math.algebra>math.calculus
meth.units>meth.measure meth.measure>meth.errors math.algebra>meth.errors meth.fair-test>prac.investigation meth.measure>prac.investigation meth.report>prac.investigation
math.graphs>prac.graph-analysis math.gradient>prac.graph-analysis prac.investigation>prac.graph-analysis kin.vectors>meth.vector-diagrams math.trig>meth.vector-diagrams
kin.distance>kin.speed math.ratio>kin.speed meth.units>kin.speed kin.speed>kin.accel kin.distance>kin.vectors math.pythag>kin.vectors kin.vectors>kin.relative kin.speed>kin.relative
kin.accel>kin.suvat math.algebra>kin.suvat kin.accel>kin.graphs math.gradient>kin.graphs kin.suvat>kin.freefall grav.field>kin.freefall kin.freefall>kin.projectile math.trig>kin.projectile kin.vectors>kin.projectile
dyn.force>dyn.balanced dyn.balanced>dyn.newton1 dyn.newton1>dyn.newton2 kin.accel>dyn.newton2 dyn.mass-weight>dyn.newton2 dyn.force>dyn.newton3 dyn.newton2>dyn.fbd kin.vectors>dyn.fbd dyn.newton3>dyn.fbd
dyn.fbd>dyn.friction dyn.newton2>dyn.circular kin.speed>dyn.circular dyn.newton2>dyn.momentum dyn.newton3>dyn.momentum dyn.circular>dyn.rotation
en.forms>en.work dyn.force>en.work en.work>en.kinetic kin.suvat>en.kinetic en.work>en.potential dyn.mass-weight>en.potential en.work>en.elastic en.kinetic>en.conservation en.potential>en.conservation
en.work>en.power en.forms>en.efficiency en.power>en.efficiency
dyn.mass-weight>grav.field grav.law>grav.field dyn.newton2>grav.law math.sci-notation>grav.law grav.law>grav.orbits dyn.circular>grav.orbits grav.orbits>grav.escape en.conservation>grav.escape grav.orbits>grav.kepler
math.ratio>fl.density meth.units>fl.density dyn.force>fl.pressure fl.pressure>fl.hydrostatic fl.density>fl.hydrostatic fl.hydrostatic>fl.pascal fl.hydrostatic>fl.buoyancy dyn.balanced>fl.buoyancy
fl.density>fl.continuity kin.speed>fl.continuity fl.continuity>fl.viscosity dyn.friction>fl.viscosity fl.continuity>fl.bernoulli en.conservation>fl.bernoulli
osc.periodic>osc.shm dyn.newton2>osc.shm osc.periodic>wave.basics wave.basics>wave.speed kin.speed>wave.speed wave.basics>snd.nature snd.nature>snd.characteristics wave.speed>snd.characteristics
wave.speed>snd.echo snd.nature>snd.echo osc.shm>osc.resonance wave.speed>wave.standing osc.resonance>wave.standing wave.speed>wave.doppler
th.temperature>th.heat th.particles>th.heat th.heat>th.transfer th.heat>th.shc en.forms>th.shc th.shc>th.latent th.particles>th.latent th.particles>th.expansion th.shc>th.mixing th.latent>th.mixing
th.mixing>th.first-law en.work>th.first-law
opt.rays>opt.reflection opt.reflection>opt.refraction math.trig>opt.refraction opt.refraction>opt.lenses opt.refraction>opt.tir
el.charge>el.field dyn.force>el.field math.sci-notation>el.field el.charge>el.current el.current>el.pd el.pd>el.resistance math.algebra>el.resistance el.resistance>el.series-parallel
el.resistance>el.energy en.power>el.energy el.energy>el.cost em.magnetism>em.induction el.current>em.induction
math.calculus>ug.vector-calc math.calculus>ug.ode en.conservation>ug.lagrangian ug.ode>ug.lagrangian ug.vector-calc>ug.maxwell em.induction>ug.maxwell el.field>ug.maxwell th.first-law>ug.thermo math.calculus>ug.thermo"""
edges=[e.split('>') for e in E.split()]
json.dump({"note":"Prerequisite map: each edge [a, b] means topic a should come before topic b. Drafted for review by a physics teacher.","nodes":[{"id":a,"name":b,"category":c,"band":d} for a,b,c,d in N],"edges":edges},open('content/graph.json','w',encoding='utf-8',newline='\n'),indent=1)
print(len(N),'nodes',len(edges),'edges')
