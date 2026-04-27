import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import numpy as np
import os
import time

MODEL_PATH="hand_landmarker_lite.task"
FREEZE_TIME=1


GESTURE_IMAGES={
 "PEACE":"imagenes/hamster.jpg",
 "THUMBS_UP":"imagenes/gato.jpg",
 "OPEN_HAND":"imagenes/gato2.jpg",
 "HANDS_HEAD":"imagenes/gato3.jpg",
 "DOUBLE_FIST":"imagenes/hamster2.jpg",
 "LEFT_SHOCKER":"imagenes/gato4.jpg"
}

BASE_DIR=os.path.dirname(os.path.abspath(__file__))

loaded={}
for g,p in GESTURE_IMAGES.items():
    loaded[g]=cv2.imread(
       os.path.join(BASE_DIR,p)
    )


# =========================
# dedos levantados
# =========================
def fingers_up(lm):

    tips=[4,8,12,16,20]
    pips=[3,7,11,15,19]

    f=[]

    f.append(
      1 if abs(
       lm[4].x-lm[2].x
      )>0.06 else 0
    )

    for i in range(1,5):
        f.append(
          1 if lm[tips[i]].y<
               lm[pips[i]].y
          else 0
        )
    return f



# =========================
# puño
# =========================
def is_fist(lm):

    closed=0

    for tip,base in [
      (8,5),
      (12,9),
      (16,13),
      (20,17)
    ]:
        if lm[tip].y>lm[base].y:
            closed+=1

    return closed>=3



# =========================
# doble puño
# =========================
def double_fist(h1,h2):

    if is_fist(h1) and is_fist(h2):
        return True

    if (
      sum(fingers_up(h1))<=1 and
      sum(fingers_up(h2))<=1
    ):
        return True

    return False



# =========================
# MANOS EN CABEZA MEJORADO
# =========================
def hands_head(h1,h2):

    f1=fingers_up(h1)
    f2=fingers_up(h2)

    abiertas=(
      sum(f1)>=4 and
      sum(f2)>=4
    )

    wrists_high=(
      h1[0].y<0.62 and
      h2[0].y<0.62
    )

    side_positions=(
      h1[0].x<0.42 and
      h2[0].x>0.58
    )

    fingers_upward=(
      h1[8].y<h1[0].y and
      h2[8].y<h2[0].y
    )

    separated=(
      abs(
       h1[0].x-h2[0].x
      )>0.28
    )

    return(
      abiertas and
      wrists_high and
      side_positions and
      fingers_upward and
      separated
    )



# =========================
# 👍
# =========================
def thumbs_up(lm):

    return(
      lm[4].y<lm[3].y and
      lm[8].y>lm[6].y and
      lm[12].y>lm[10].y and
      lm[16].y>lm[14].y and
      lm[20].y>lm[18].y
    )



# =========================
# 🤙
# =========================
def left_shocker(lm):

    thumb=(
      abs(
      lm[4].x-lm[2].x
      )>0.06
      or
      lm[4].y<lm[3].y
    )

    pinky=(
      lm[20].y<lm[18].y
    )

    index_down=lm[8].y>lm[6].y
    middle_down=lm[12].y>lm[10].y
    ring_down=lm[16].y>lm[14].y

    return(
      thumb and
      pinky and
      index_down and
      middle_down and
      ring_down
    )



# =========================
# mano abierta frente cara
# =========================
def open_hand(lm):

    f=fingers_up(lm)

    cx=np.mean(
      [p.x for p in lm]
    )

    return(
      sum(f)>=4 and
      0.35<cx<0.65
    )



# =========================
# detectar gestos
# =========================
def detect_gesture(hands):

    if not hands:
        return "NONE"


    # DOS MANOS
    if len(hands)==2:

        # prioridad máxima
        if hands_head(
          hands[0],
          hands[1]
        ):
            return "HANDS_HEAD"


        if double_fist(
          hands[0],
          hands[1]
        ):
            return "DOUBLE_FIST"



    lm=hands[0]
    f=fingers_up(lm)


    if thumbs_up(lm):
        return "THUMBS_UP"


    if left_shocker(lm):
        return "LEFT_SHOCKER"


    if f==[0,1,1,0,0]:
        return "PEACE"


    if open_hand(lm):
        return "OPEN_HAND"


    return "NONE"



# =========================
# panel imagen
# =========================
def animal_panel(
 gesture,w,h
):

    panel=np.zeros(
      (h,w,3),
      dtype=np.uint8
    )

    if gesture=="NONE":
        return panel


    img=loaded[gesture]

    ih,iw=img.shape[:2]

    scale=min(
      w/iw,
      h/ih
    )

    nw=int(iw*scale)
    nh=int(ih*scale)

    img=cv2.resize(
      img,
      (nw,nh)
    )

    x=(w-nw)//2
    y=(h-nh)//2

    panel[
      y:y+nh,
      x:x+nw
    ]=img

    return panel



# =========================
# MAIN
# =========================
def main():

    if not os.path.exists(
      MODEL_PATH
    ):
        print(
          "Falta hand_landmarker_lite.task"
        )
        return


    base_options=python.BaseOptions(
      model_asset_path=MODEL_PATH
    )

    options=vision.HandLandmarkerOptions(
      base_options=base_options,
      num_hands=2
    )

    detector=vision.HandLandmarker.create_from_options(
       options
    )


    cap=cv2.VideoCapture(0)

    cap.set(
      cv2.CAP_PROP_FRAME_WIDTH,
      640
    )
    cap.set(
      cv2.CAP_PROP_FRAME_HEIGHT,
      360
    )


    cv2.namedWindow(
      "Gestos",
      cv2.WINDOW_NORMAL
    )


    locked_gesture="NONE"
    freeze_until=0


    while True:

        ok,frame=cap.read()

        if not ok:
            break


        frame=cv2.flip(
          frame,
          1
        )

        h,w=frame.shape[:2]


        rgb=cv2.cvtColor(
          frame,
          cv2.COLOR_BGR2RGB
        )

        mp_image=mp.Image(
          image_format=mp.ImageFormat.SRGB,
          data=rgb
        )


        result=detector.detect(
           mp_image
        )


        hands=[]

        if result.hand_landmarks:

            for hand in result.hand_landmarks:

                hands.append(hand)

                for p in hand:

                    x=int(p.x*w)
                    y=int(p.y*h)

                    cv2.circle(
                       frame,
                       (x,y),
                       3,
                       (0,255,0),
                       -1
                    )



        detected=detect_gesture(
           hands
        )


        # congelar SOLO imagen derecha
        if time.time()<freeze_until:
            gesture=locked_gesture
        else:
            gesture=detected

            if gesture!="NONE":
                locked_gesture=gesture
                freeze_until=(
                   time.time()+
                   FREEZE_TIME
                )



        cv2.putText(
          frame,
          gesture,
          (20,40),
          cv2.FONT_HERSHEY_SIMPLEX,
          1,
          (0,255,0),
          2
        )


        panel=animal_panel(
          gesture,
          w,
          h
        )


        combo=np.hstack(
          [frame,panel]
        )


        cv2.imshow(
          "Gestos",
          combo
        )


        if cv2.waitKey(1)&0xFF==ord("q"):
            break


    cap.release()
    cv2.destroyAllWindows()



if __name__=="__main__":
    main()