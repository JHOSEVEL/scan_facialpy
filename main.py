import cv2
import mediapipe as mp

# Módulos do Mediapipe e aqui inicia acesso a camera
mp_facial = mp.solutions.face_detection
mp_drawing = mp.solutions.drawing_utils

# 1. Acessar a Webcam (0 é a câmera padrão)
cap = cv2.VideoCapture(0)

# Configurar a detecção (confiança mínima de 50%)
with mp_facial.FaceDetection(model_selection=0, min_detection_confidence=0.8) as face_detection:
    
    print("Pressione 'q' para fechar a janela.")

    while cap.isOpened():
        success, frame = cap.read()
        if not success:
            print("Erro ao acessar a câmera.")
            break

        # O Mediapipe trabalha com cores RGB, mas o OpenCV usa BGR
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = face_detection.process(frame_rgb)

        # Desenhar as marcações de rosto se houver detecção
        if results.detections:
            for detection in results.detections:
                mp_drawing.draw_detection(frame, detection)

        # Exibir o resultado em uma janela
        cv2.imshow('Detecçao Facial - Portfólio', frame)

        # Sair do loop ao apertar a tecla 'q'
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

# Limpar recursos
cap.release()
cv2.destroyAllWindows()