# AI / Wireless Robotic Hand Project

A robotic hand project combining **Arduino**, **servo motors**, **wireless communication**, **3D-printed mechanical parts**, and an optional **Computer Vision / MediaPipe hand-tracking control mode**.

This project was built as an experimental prototype to control a robotic hand using two approaches:

1. **Wireless glove control** using flex sensors and NRF24L01 modules.
2. **AI hand-tracking control** using Python, OpenCV, MediaPipe, and Arduino serial communication.

The goal was to create a practical robotic hand that can imitate finger movements and demonstrate the connection between hardware, embedded systems, and AI-based interaction.

---

## Project Features

- 3D-printed robotic hand structure
- Five-finger servo control
- Wireless glove-based control using flex sensors
- NRF24L01 transmitter and receiver communication
- Arduino-based receiver for servo movement
- Python + OpenCV + MediaPipe hand-tracking control mode
- Serial communication between Python and Arduino
- Circuit diagrams, photos, and demo videos included
- 3D model files included for the robotic hand parts

---

## Technologies Used

- Arduino
- C / C++ for Arduino
- Python
- OpenCV
- MediaPipe
- PySerial
- NRF24L01 wireless module
- Servo motors
- Flex sensors
- 3D printing / STL models

---

## Project Structure

```text
src/
  arduino/
    transmitter-glove/
    receiver-hand/
  python-arduino/

hardware/
  circuit-diagrams/
  3d-models/

media/
  images/
  videos/

docs/
  references/
  original/
```

---

## System Concept

The system can work in two modes:

### 1. Wireless Glove Control

The glove uses flex sensors to read finger bending values. These values are sent wirelessly using an NRF24L01 module from the transmitter Arduino to the receiver Arduino. The receiver controls the servo motors inside the robotic hand.

### 2. AI / Computer Vision Control

The Python application uses a camera with MediaPipe hand landmarks to detect whether each finger is open or closed. Based on the detected finger state, the program sends commands through serial communication to Arduino, which controls the robotic hand servos.

---

## Hardware Preview

### Robotic Hand Photos

![Robotic Hand Photo 1](media/images/robotic-hand-photo-1.jpeg)

![Robotic Hand Photo 2](media/images/robotic-hand-photo-2.jpeg)

### Circuit Diagrams

![Transmitter Circuit](media/images/transmitter-circuit.jpg)

![Receiver Circuit](media/images/receiver-circuit.jpg)

---

## Demo Videos

GitHub may open the videos as downloadable/viewable files.

- [Demo Video 1](media/videos/demo-video-1.mp4)
- [Demo Video 2](media/videos/demo-video-2.mp4)

### Video Thumbnails

![Demo Video 1 Thumbnail](media/images/demo-video-1-thumbnail.jpg)

![Demo Video 2 Thumbnail](media/images/demo-video-2-thumbnail.jpg)

---

## Source Code

This repository includes the main prototype source files:

- Arduino transmitter code for the glove
- Arduino receiver code for the robotic hand
- Python hand-tracking control script
- Arduino serial-control example

The code is shared as a portfolio/prototype version and may need hardware-specific adjustments such as COM port, servo pins, calibration values, and sensor mapping ranges.

---

## Important Notes

- This is a prototype / portfolio project.
- Servo calibration and flex sensor mapping values may need adjustment depending on the hardware setup.
- The Python script may require changing the serial port, for example `COM4` on Windows or `/dev/ttyUSB0` / `/dev/tty.usbmodem...` on macOS/Linux.
- The 3D model files are included for project presentation and replication reference.

---

## References

Some external references used during research and prototyping are listed in:

```text
docs/references/sources.md
```

---

## License and Usage

All rights reserved.

This project is published for portfolio and demonstration purposes. Unauthorized commercial use, redistribution, or claiming this project as another person's work is not permitted without written permission from the author.

---

## Author

**Hasan Abdulsalam Mohammed**  
Computer Science Graduate  
AI, Robotics, Computer Vision, Embedded Systems, and Software Development
