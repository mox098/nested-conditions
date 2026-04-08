# 1) Ask the student if they had a medical cause and store the answer in `medical_cause`.
medical_cause=(input("Have you had medical cause?")).strip().upper()
# (Also clean the input so it becomes either 'Y' or 'N'.)ye

# 2) If `medical_cause` is 'Y':
if medical_cause=="Y":
# - Print that the student is allowed to attend the exam.
    print("allowed to attend exam")
# 3) Otherwise (medical_cause is 'N'):
else:
# a) Ask for the student’s attendance percentage and store it in `atten`.
    atten=int(input("enter attendence percentage"))
# b) If `atten` is 75 or more:
    if atten>=75:
# - Print "Allowed"
        print("allowed")
# c) Else:
    else:
# - Print "Not allowed"
        print("not allowed")
