import cv2
import HandTrackingModule as htm

cap = cv2.VideoCapture(0)

tipIds = [4, 8, 12, 16, 20]

detector = htm.handDetector(detectionCon=0.75)

while True:

    success, img = cap.read()

    if not success:
        print("Camera Frame Failed")
        continue

    img = detector.findHands(img)

    lmList = detector.findPosition(img, draw=False)

    if len(lmList) != 0:

        fingers = []

        # Thumb
        if lmList[4][1] > lmList[3][1]:
            fingers.append(1)
        else:
            fingers.append(0)

        # Other fingers
        for id in range(1, 5):

            if lmList[tipIds[id]][2] < lmList[tipIds[id] - 2][2]:
                fingers.append(1)
            else:
                fingers.append(0)

        totalFingers = fingers.count(1)

        cv2.rectangle(img, (20, 20), (220, 170),
                      (0, 255, 0), cv2.FILLED)

        cv2.putText(img, str(totalFingers),
                    (70, 130),
                    cv2.FONT_HERSHEY_PLAIN,
                    5,
                    (255, 0, 0),
                    5)

    cv2.imshow("Finger Counter", img)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()