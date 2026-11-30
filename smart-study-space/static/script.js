const grid=document.querySelector('#desks');
const status=document.querySelector('#status');
async function load(){
  try{
    const response=await fetch('/api/desks');
    if(!response.ok)throw new Error('Fetch failed');
    const data=await response.json();
    for(const name of ['total','available','occupied'])document.getElementById(name).textContent=data.summary[name];
    grid.replaceChildren();
    for(const desk of data.desks){
      const button=document.createElement('button');button.className='desk';
      const icon=document.createElement('span');icon.className='icon';icon.textContent='▤';
      const title=document.createElement('strong');title.textContent=desk.name;
      const state=document.createElement('span');state.className=desk.occupied?'occupied':'available';state.textContent=desk.occupied?'Occupied':'Available';
      const hint=document.createElement('small');hint.textContent='Click to simulate change';
      button.append(icon,title,state,hint);button.setAttribute('aria-label',`${desk.name}, ${state.textContent}, simulate change`);
      button.addEventListener('click',()=>toggle(desk.id));grid.append(button);
    }
    status.textContent='Simulation data — no live sensors connected.';
  }catch(error){status.textContent='Unable to load desk data. Check the Flask server.';}
}
async function toggle(id){
  try{const response=await fetch(`/api/desks/${encodeURIComponent(id)}/toggle`,{method:'POST'});if(!response.ok)throw new Error('Update failed');await load();}
  catch(error){status.textContent='Unable to update the simulated desk.';}
}
load();
