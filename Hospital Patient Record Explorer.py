# Hospital Patient Record Explorer
## NumPy Indexing and Slicing Practical


import numpy as np

# ==================================================
# STEP 1: IMPORT NUMPY AND CREATE THE DATASET
# ==================================================

patients = np.array([
    [101, 25, 110,  90,  72, 22],
    [102, 45, 140, 160,  85, 28],
    [103, 65, 150, 190,  90, 31],
    [104, 35, 120, 100,  75, 24],
    [105, 70, 160, 220,  95, 33],
    [106, 55, 135, 130,  80, 27],
    [107, 62, 145, 180,  88, 30],
    [108, 28, 115,  95,  70, 21],
    [109, 75, 170, 250, 100, 35],
    [110, 50, 130, 110,  78, 26],
    [111, 66, 155, 200,  92, 32],
    [112, 40, 125, 105,  76, 25],
    [113, 68, 150, 210,  94, 34],
    [114, 30, 118,  98,  73, 23],
    [115, 58, 138, 145,  82, 29]
])

# Display Dataset
print("\n" + "=" * 76)
print("                     HOSPITAL PATIENT RECORD")
print("=" * 76)

print(f"{'Patient ID':<12}{'Age':<8}{'Blood Pressure':<18}{'Sugar Level':<15}{'Heart Rate':<13}{'BMI':<5}")
print("-" * 76)

for patient in patients:
    print(f"{patient[0]:<12}{patient[1]:<8}{patient[2]:<18}{patient[3]:<15}{patient[4]:<13}{patient[5]:<5}")

print("=" * 76)
print("Total Patients:", len(patients))


# ==================================================
# STEP 2: DISPLAY FIRST AND LAST PATIENT
# ==================================================

print("\n" + "-" * 76)
print("                     FIRST AND LAST PATIENT")
print("-" * 76)

# First patient
print("\nFirst Patient:",patients[0])

# Last patient
print("\nLast Patient:",patients[-1])


# ==================================================
# STEP 3: DISPLAY ALL BLOOD PRESSURE VALUES
# ==================================================

print("\n" + "-" * 76)
print("                   ALL BLOOD PRESSURE VALUES")
print("-" * 76)

blood_pressure = patients[:, 2]

print("\nBlood Pressure:\n")
print(blood_pressure)


# ==================================================
# STEP 4: DISPLAY ONLY AGE AND BMI COLUMNS
# ==================================================

print("\n" + "-" * 76)
print("                                AGE AND BMI")
print("-" * 76)

age_bmi = patients[:, [1, 5]]

print("\nAge and BMI Values:\n")
print(age_bmi)


# ==================================================
# STEP 5: RETRIEVE PATIENTS 5 TO 15
# ==================================================

print("\n" + "-" * 76)
print("                           PATIENTS 5 TO 15")
print("-" * 76)

selected_patients = patients[4:15]

print("\nSelected Patient Records:\n")
print(selected_patients)


# ==================================================
# STEP 6: IDENTIFY PATIENTS WITH HIGH BLOOD PRESSURE
# ==================================================

print("\n" + "-" * 76)
print("           PATIENTS WITH HIGH BLOOD PRESSURE")
print("-" * 76)

# Assumption: High BP = 140 mmHg or above

high_bp = patients[patients[:, 2] >= 140]

print("\nHigh Blood Pressure Patients:\n")
print(high_bp)


# ==================================================
# STEP 7: EXTRACT SENIOR CITIZENS
# ==================================================

print("\n" + "-" * 76)
print("                 SENIOR CITIZENS (AGE > 60)") 
print("-" * 76)

senior_patients = patients[patients[:, 1] > 60]

print("\nSenior Citizen Records:\n")
print(senior_patients)


# ==================================================
# BONUS: HIGH BLOOD PRESSURE AND HIGH SUGAR LEVELS
# ==================================================

print("\n" + "-" * 76)
print("         HIGH BLOOD PRESSURE AND HIGH SUGAR")
print("-" * 76)

# Conditions:
# Blood Pressure >= 140
# Sugar Level >= 180

high_risk = patients[
    (patients[:, 2] >= 140) &
    (patients[:, 3] >= 180)
]

print("\nPatients Meeting Both Conditions:\n")
print(high_risk)


# ==================================================
# END OF PROGRAM
# ==================================================

print("\n" + "=" * 76)
print("             END OF PATIENT RECORD ANALYSIS")
print("=" * 76)

