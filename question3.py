scores=[]
def calculate_average(scores):
  count=0
  sum=0
  for score in scores:
    sum = sum + score
    count += 1
  average= sum / count
  return average


def get_letter_grade(average):
  if average >= 90:
    result= 'A'
    return result
  elif average == 89 or average >=80:
    result='B'
    return result
  elif average == 79 or average >=70:
    result="C"
    return result
  elif average ==69 or average >=60:
    result= 'D'
    return result
  else:
    result="F"
    return result

while True:
  test_scores= int(input ("How many test scores do you want to enter:"))
  score_list=[]
  while test_scores > 0:
    test_score= int(input("enter your score:"))
    score_list.append(test_score)
    test_scores -=1
  
  avg= calculate_average(score_list)
  grade = get_letter_grade(avg)

  print(f" averge: {avg}")
  print(f"grade: {grade}")
  
  break