import re

with open("MALGORAND_min.aut", "r") as lts:

   transitions = []
   for line in lts:
      line = line.strip()
      if line and not line.startswith("des"):
         line_list = line.strip("()").split(",")
         if line_list[1].strip() == 'BOYCOTT':
            states = set()
            states.add(int(line_list[0]))
            states.add(int(line_list[2]))
            transitions.append(states)

with open ("classes.txt", "r") as classes:

   class_list = []
   for line in classes:
      match = re.match(r'^(\d+) = \{(.*)\}$', line.strip())
      if match:
         eq_class = match.group(2).split()
         num_class = set()
         for cla in eq_class:
            num_class.add(int(cla[0]))
         class_list.append(num_class)
   result = all(any(s1.issubset(s2) for s2 in class_list) for s1 in transitions)
   if result:
      print("TRUE")
   else:
      print("FALSE")
