print("--- EMERGECY TRIAGE SYSTEM ---")
heart_rate = int(input("Enter patient's heart rate (bpm):"))
# hệ thống phân loại ưu tiên
if heart_rate >120 :
    print("Prioeity: RED - Critical condition! Immerdiate action required.")
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate <60:
    print("priority: BLUE - Bradycardia. Require ultrasound.")
else:
    print("Priorrity: GREEN - Stable. Please wait in the lobby.")

print("Triage process completed.")