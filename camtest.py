import cv2

# カメラインデックス（環境によって変わる）
cam_ids = range(0,100)

caps = [cv2.VideoCapture(i,cv2.CAP_DSHOW) for i in cam_ids]

# 開けてるかチェック
for i, cap in enumerate(caps):
    if not cap.isOpened():
        print(f"Camera {i} failed to open")

while True:
    frames = []
    
    for cap in caps:
        ret, frame = cap.read()
        if not ret:
            frame = None
        frames.append(frame)

    # 表示
    for i, frame in enumerate(frames):
        if frame is not None:
            cv2.imshow(f"Camera {i}", frame)

    # qで終了
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# 解放
for cap in caps:
    cap.release()

cv2.destroyAllWindows()