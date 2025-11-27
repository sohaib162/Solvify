FAILURE = 'FAILURE'

def solve(csp):
  
  result = backtrack({}, csp['variables'], csp)
  if result == FAILURE: return result
  return { k:v[0] for k,v in result.iteritems() } 
  
def backtrack(assignments, unassigned, csp):
  
  if finished(unassigned): return assignments
  var = select_unassigned_variable(unassigned)
  values = order_values(var, assignments, unassigned, csp)
  del unassigned[var]

  for value in values:
    assignments[var] = [value]
    v = enforce_consistency(assignments, unassigned, csp)
    if any_empty(v): continue 
    u = { var:val for var,val in v.iteritems() if var not in assignments }
    result = backtrack(assignments.copy(), u, csp)
    if result != FAILURE: return result

  return FAILURE

def finished(unassigned):
  return len(unassigned) == 0

def any_empty(v):
  return any((len(values) == 0 for values in v.itervalues()))

def partial_assignment(assignments, unassigned):
  
  v = unassigned.copy()
  v.update(assignments)
  return v

def enforce_consistency(assignments, unassigned, csp):
  

  def remove_inconsistent_values(head, tail, constraint, variables):
   
    valid_tail_values = [t for t in variables[tail] if any((constraint(h, t) for h in variables[head]))]
    removed = len(variables[tail]) != len(valid_tail_values)
    variables[tail] = valid_tail_values
    return removed

  def incoming_constraints(node):
    
    return [(h, t, c) for h, t, c in csp['constraints'] if h == node]
    
  queue, variables = csp['constraints'][:], partial_assignment(assignments, unassigned)
  while len(queue):
    head, tail, constraint = queue.pop(0)
    if remove_inconsistent_values(head, tail, constraint, variables):
      queue.extend(incoming_constraints(tail)) 
  return variables

def select_unassigned_variable(unassigned):
 
  return min(unassigned.keys(), key=lambda k: len(unassigned[k]))
    
def order_values(var, assignments, unassigned, csp):
 
  def count_vals(vars):
    return sum((len(vars[v]) for v in unassigned if v != var)) 

  def values_eliminated(val):
    assignments[var] = [val]
    new_vals = count_vals(enforce_consistency(assignments, unassigned, csp)) 
    del assignments[var]
    return new_vals

  return sorted(unassigned[var], key=values_eliminated, reverse=True)
