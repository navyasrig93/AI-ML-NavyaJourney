# prob_head = 1/2
# print(prob_head)

# dice = [1,2,3,4,5,6]

# #probability of getting 6
# prob_six = 1/6
# print(f"probability of getting six: {prob_six}")

# #probability of getting even numbers
# prob_even = 3/6
# print(f"Probability of getting even numbers: {prob_even}")

# #probability of getting number less than 4
# prob_less_than_4 = 3/6
# print(f"Probability of getting number less than 4: {prob_less_than_4}")

students = 100
passed = 85
failed = 15

prob_passed = passed/students
print(f"Probability of passing: {prob_passed}")

prob_failed = failed/students
print(f"Probability of failing: {prob_failed}")

print(f"Percentage  of passing : {prob_passed * 100}")

print(f"Students have an {prob_passed * 100}% probability of passing.")

print(f"Only {prob_failed * 100}% of students failed.")

if prob_passed > prob_failed:
  print(f"Success rate is significantly higher than failure rate.")
else:
  print(f"Failure rate is higher than success rate.")

if (prob_passed * 100 > 55.0):
  print("Most students are likely to pass.")
else:
  print("Most students are likely to fail.")

print("Academic performance appears strong overall.")
