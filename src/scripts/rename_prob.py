import re
from math import prod

# Step 1: Change the various probabilistic channels to "prob"
#         and their symbolic parameters to concrete probabilities

def transform_prob_actions(line):

   replacements = {
      "PROB_H": "prob",
      "PROB_V": "prob",
      "PROB_F": "prob",
      "!P_H": "0.5",
      "!1_MINUS_P_H": "0.5",
      "!P_V": "0.375",
      "!1_MINUS_P_V": "0.625",
      "!P_F": "0.5",
      "!1_MINUS_P_F": "0.5",
   }
   for old, new in replacements.items():
      line = line.replace(old, new)
   return line

# Step 2: Replace concrete probabilities with their product

number_pattern = r'-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?'
line_pattern = re.compile(rf'^(\w+)((?:\s+{number_pattern})+)\s*$')

def replace_numbers_with_product(line):

   match = line_pattern.match(line.strip())
   if match:
      word = match.group(1)
      numbers = re.findall(number_pattern, match.group(2))
      numbers = [float(n) for n in numbers]
      product = prod(numbers)
      return f"{word} {product:.10f}\n"
   return line

# Main

with open("labels1.txt", "r", encoding="utf-8") as infile, \
     open("labels2.txt", "w", encoding="utf-8") as outfile:

   for line in infile:
      line = transform_prob_actions(line)
      line = replace_numbers_with_product(line)
      outfile.write(line)
