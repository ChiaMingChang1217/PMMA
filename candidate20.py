import json,sys,time,resource,fcntl
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent))
out=root/'candidate20'
out.mkdir(exist_ok=True)
lock=open(out/'run.lock','a')
fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
D,P,R=map(int,sys.argv[1:4])
H=65
assert 1<=R<=10 and (D,P) in [(35,40),(40,30)]
import numpy as np
import foam_ml_single_case as f
def source(D,P,R):
 name=f'd{D}p0_p{P}_r{R:02}.json'
 x=json.loads((root.parent/'periodic_multiphysics_dataset'/name).read_text())
 src=json.loads((root.parent/'ml_dataset'/name).read_text())
 assert x['passed'] and x['packing_seed']==src['packing_seed'] and x['sphere_count']==src['sphere_count']
 assert x['rve_edge_um']==200 and x['replicate']==R and x['diameter_um']==D and abs(x['target_porosity']-P/100)<1e-9
 x.update(seed=x['packing_seed'],L=200,cad=x['geometric_porosity'],N=x['sphere_count'])
 x['centres']=f.relax_periodic_hard_spheres(x['N'],D/200,x['seed']).tolist()
 return x
def cells(x):return x['polymer_tetrahedra']+x['air_tetrahedra']
def result(x):
 k=x['effective_conductivity_isotropic_mean_w_mk']
 E=x['effective_youngs_modulus_isotropic_mean_pa']/1e9
 assert np.isfinite([k,E]).all()
 return k,E,k<=(.126 if D==35 else .145) and E>=(1.50 if D==35 else 1.85)
if '--check' in sys.argv:
 for i,j in [(35,40),(40,30)]:
  for n in range(1,11):source(i,j,n)
 print('Verified all 20 input pairs and regenerated centres')
 sys.exit()
base=source(D,P,R)
dest=out/f'd{D}_p{P}_L200_r{R}_h65.json'
if dest.exists():
 x=json.loads(dest.read_text())
 assert x['scale']==65 and x['centres']==base['centres'] and x['seed']==base['seed'] and cells(x)>cells(base)
 assert x['thermal_passed'] and x['mechanical_passed']
 print('verified',dest.name,result(x))
 sys.exit()
prev=base
avail=int(Path('/proc/meminfo').read_text().split('MemAvailable:')[1].split()[0])/1024
ref=json.loads((root/'fine12'/'d30_p50_L200_r1_h65.json').read_text())
need=1400+1.35*ref['MiB']
print(dest.name,'available / estimated required MiB',round(avail),round(need),flush=True)
if avail<need:sys.exit(75)
start=time.monotonic()
import numpy as np
import foam_ml_single_case as f
import foam_periodic_homogenization as h
errors=[]
for i,j in [(None,None),(5,1),(1,1)]:
 try:
  m,t,_,q=f.build_periodic_mesh(np.array(base['centres']),D/200,H/100,i,j,refinement_check=True)
  break
 except RuntimeError as e:
  if 'memory' in str(e).lower() or 'bad_alloc' in str(e):sys.exit(137)
  errors.append(str(e))
else:raise RuntimeError(errors)
a=h.solve_periodic_thermal_tensor(m,t,polymer_conductivity=.21,air_conductivity=.026)
b=h.solve_periodic_elastic_tensor(m,t,air_regularization_ratio=1e-6,direct_solver=False)
assert a['thermal_passed'] and b['mechanical_passed']
assert sum(a[k] for k in ['polymer_tetrahedra','air_tetrahedra'])>sum(prev[k] for k in ['polymer_tetrahedra','air_tetrahedra'])
r={k:base[k] for k in ['seed','L','centres','cad','N','diameter_um','target_porosity','replicate']}
r.update(**a,**b,**q,scale=H,actual_scale=H,mesh_retry_history=errors,seconds=time.monotonic()-start,MiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024)
r.update(original_k_E_pass=result(base),fine_k_E_pass=result(r))
tmp=dest.with_suffix('.tmp')
tmp.write_text(json.dumps(r,allow_nan=False,indent=2))
tmp.replace(dest)
print('PASS',dest.name,r['seconds'],r['MiB'])
