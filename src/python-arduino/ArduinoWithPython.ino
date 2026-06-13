#include <Servo.h>

// تعريف كائنات السيرفو لكل إصبع
Servo servoThumb;
Servo servoIndex;
Servo servoMiddle;
Servo servoRing;
Servo servoPinky;

// دالة لتحريك السيرفو مع تعيين وقت تأخير مخصص لكل سيرفو بناءً على الحركة المطلوبة
void moveServo(Servo &servo, int angle, int delayTime) {
  servo.write(angle);  // تحريك السيرفو إلى الزاوية المطلوبة
  delay(delayTime);    // انتظار الوقت المخصص للسماح للسيرفو بالتحرك
  servo.write(90);     // التوقف عند زاوية 90 بعد الحركة
}

void setup() {
  Serial.begin(9600);        // بدء الاتصال التسلسلي

  // توصيل السيرفو إلى المنافذ
  servoThumb.attach(9);
  servoIndex.attach(7);
  servoMiddle.attach(8);
  servoRing.attach(10);
  servoPinky.attach(11);
}

void loop() {
  if (Serial.available() > 0) {
    String command = Serial.readStringUntil('\n');   // قراءة الأمر القادم من Python
    Serial.println(command);                         // طباعة الأمر للتأكد من استلامه

    // تقسيم الأمر إلى الإصبع والزواية
    int separatorIndex = command.indexOf(':');
    if (separatorIndex != -1) {
      String finger = command.substring(0, separatorIndex);  // اسم الإصبع
      int angle = command.substring(separatorIndex + 1).toInt();  // الزاوية

      // تعيين وقت تأخير مختلف لكل سيرفو
      if (finger == "thumb") {
        moveServo(servoThumb, angle, 500);  // الإبهام: وقت تأخير 1 ثانية
      } else if (finger == "index") {
        moveServo(servoIndex, angle, 800);   // السبابة: وقت تأخير 0.8 ثانية
      } else if (finger == "middle") {
        moveServo(servoMiddle, angle, 550);  // الوسطى: وقت تأخير 0.9 ثانية
      } else if (finger == "ring") {
        moveServo(servoRing, angle, 500);   // البنصر: وقت تأخير 1.1 ثانية
      } else if (finger == "pinky") {
        moveServo(servoPinky, angle, 500);   // الخنصر: وقت تأخير 0.7 ثانية
      }
    }
  }
}