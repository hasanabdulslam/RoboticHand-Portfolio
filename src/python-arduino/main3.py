import cv2
import mediapipe as mp
import serial
import time

# إعداد الاتصال مع Arduino
arduino = serial.Serial(port='COM4', baudrate=9600, timeout=1)
time.sleep(2)  # تأخير للتأكد من أن الاتصال التسلسلي جاهز

# إعداد Mediapipe لتحليل اليد
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(static_image_mode=False, max_num_hands=1, min_detection_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

# إرسال الأوامر إلى Arduino مع تحديد الإصبع وزاوية السيرفو
def send_command(finger, angle):
    message = f"{finger}:{angle}\n"
    arduino.write(message.encode())  # إرسال الأمر إلى Arduino
    print(f"Command sent for {finger}: {angle}")
    time.sleep(0.5)  # تأخير للسماح للسيرفو بالتحرك بالكامل

# التحقق من حالة الإصبع (مغلق أو مفتوح) بناءً على نقاط اليد
def is_finger_closed(landmarks, finger_points):
    base = landmarks[finger_points[0]].y
    tip = landmarks[finger_points[1]].y
    return tip > base  # الإصبع مغلق إذا كان الطرف أسفل القاعدة

# التحقق من حالة الإبهام
def is_thumb_closed(landmarks):
    thumb_tip = landmarks[4].x
    thumb_mcp = landmarks[2].x
    return thumb_tip < thumb_mcp # الإبهام مغلق إذا كان الطرف أقرب للجسم

# فتح الكاميرا
cap = cv2.VideoCapture(0)

# حالات الأصابع السابقة لتجنب إرسال أوامر متكررة
thumb_prev_state = False
index_prev_state = False
middle_prev_state = False
ring_prev_state = False
pinky_prev_state = False

# إعداد Cooldown لتجنب إرسال الأوامر بسرعة كبيرة
last_command_time = time.time()  # تخزين الوقت الحالي
cooldown_time_per_finger = 0.5  # مدة الـ cooldown لكل إصبع
cooldown_active = False  # متغير لتتبع حالة الكول داون

if __name__ == "__main__":
    while True:
        success, frame = cap.read()  # قراءة الفريم من الكاميرا
        if not success:
            break

        # تحويل الفريم إلى RGB قبل معالجته بواسطة Mediapipe
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = hands.process(frame_rgb)

        # التحقق مما إذا كانت فترة الـ Cooldown نشطة
        current_time = time.time()
        if cooldown_active and current_time - last_command_time < total_fingers_changed * cooldown_time_per_finger:
            # تجاهل قراءة حالة الأصابع إذا كانت فترة الـ Cooldown نشطة
            continue
        else:
            cooldown_active = False  # إلغاء تنشيط الكول داون إذا انتهت الفترة

        # تحقق إذا كانت النتائج تحتوي على بيانات اليد
        if results.multi_hand_landmarks:
            total_fingers_changed = 0  # لاحتساب عدد الأصابع التي تغيرت حالتها

            for hand_landmarks in results.multi_hand_landmarks:
                # رسم الهيكل العظمي لليد
                mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

                landmarks = hand_landmarks.landmark

                # تحقق من حالة الإبهام
                thumb_closed = is_thumb_closed(landmarks)
                # تحقق من حالة السبابة
                index_closed = is_finger_closed(landmarks, [5, 8])
                # تحقق من حالة الوسطى
                middle_closed = is_finger_closed(landmarks, [9, 12])
                # تحقق من حالة البنصر
                ring_closed = is_finger_closed(landmarks, [13, 16])
                # تحقق من حالة الخنصر
                pinky_closed = is_finger_closed(landmarks, [17, 20])

                # التحقق من حالة الإبهام وإرسال الأمر المناسب
                if thumb_closed != thumb_prev_state:
                    if thumb_closed:
                        send_command("thumb", 180)
                    else:
                        send_command("thumb", 0)
                    thumb_prev_state = thumb_closed
                    total_fingers_changed += 1  # زيادة عدد الأصابع التي تغيرت حالتها

                # التحقق من حالة السبابة
                if index_closed != index_prev_state:
                    if index_closed:
                        send_command("index", 180)
                    else:
                        send_command("index", 0)
                    index_prev_state = index_closed
                    total_fingers_changed += 1  # زيادة عدد الأصابع التي تغيرت حالتها

# التحقق من حالة الوسطى
                if middle_closed != middle_prev_state:
                    if middle_closed:
                        send_command("middle", 180)
                    else:
                        send_command("middle", 0)
                    middle_prev_state = middle_closed
                    total_fingers_changed += 1  # زيادة عدد الأصابع التي تغيرت حالتها

                # التحقق من حالة البنصر
                if ring_closed != ring_prev_state:
                    if ring_closed:
                        send_command("ring", 180)
                    else:
                        send_command("ring", 0)
                    ring_prev_state = ring_closed
                    total_fingers_changed += 1  # زيادة عدد الأصابع التي تغيرت حالتها

                # التحقق من حالة الخنصر
                if pinky_closed != pinky_prev_state:
                    if pinky_closed:
                        send_command("pinky", 180)
                    else:
                        send_command("pinky", 0)
                    pinky_prev_state = pinky_closed
                    total_fingers_changed += 1  # زيادة عدد الأصابع التي تغيرت حالتها

                # تحديث الوقت الأخير الذي تم فيه إرسال أمر وتفعيل الكول داون
                last_command_time = current_time
                cooldown_active = True  # تفعيل الكول داون بعد إرسال الأوامر

        else:
            # في حالة عدم وجود يد مرئية: ارجع كل الأصابع إلى الوضع الافتراضي (الفتح)
            if thumb_prev_state == True:
                send_command("thumb", 0)
                thumb_prev_state = False

            if index_prev_state == True:
                send_command("index", 0)
                index_prev_state = False

            if middle_prev_state == True:
                send_command("middle", 0)
                middle_prev_state = False

            if ring_prev_state == True:
                send_command("ring", 0)
                ring_prev_state = False

            if pinky_prev_state == True:
                send_command("pinky", 0)
                pinky_prev_state = False

        # عرض الفيديو
        cv2.imshow("Hand Tracking", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

    #Created and Developed by:Hassan Abdulslam Mohammed