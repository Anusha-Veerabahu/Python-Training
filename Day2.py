#Shopping Bill Calculator
num1 = float(input())
num2 = float(input())
print("Total Bill:", num1 + num2)
print("Higher Price:", max(num1, num2))
print("Lower Price:", min(num1, num2))

#Student Mark Percentage
marks = float(input())
total = float(input())
percentage = (marks / total) * 100
print(f"{percentage:.2f}")

#Delivery Distance Calculator
distance = float(input())
print(int(distance))

#Room Flooring Calculator
l = float(input())
w = float(input())
area = l * w
perimeter = 2 * (l + w)
print(f"Area: {area:.2f}")
print(f"Perimeter: {perimeter:.2f}")

#Packaging Calculator
items = int(input())
cap = int(input())
ans = items // cap
if items % cap != 0:
  ans+=1
print(ans)
