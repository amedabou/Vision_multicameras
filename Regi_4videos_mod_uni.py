import cv2
from ultralytics import YOLO
import os

# Charger le modèle YOLOv8 pré-entraîné
model = YOLO('best.pt')

# Liste des vidéos à traiter
videos = [
    "C:/Users/Admin/Desktop/Nouveau dossier/videos/video1.mp4",
    "C:/Users/Admin/Desktop/Nouveau dossier/videos/video2.mp4",
    "C:/Users/Admin/Desktop/Nouveau dossier/videos/video3.mp4"
]

# Ouverture des vidéos
caps = [cv2.VideoCapture(video) for video in videos]
if not all(cap.isOpened() for cap in caps):
    print("Erreur: Impossible d'ouvrir une ou plusieurs vidéos.")
    exit()

# Obtenir les propriétés de la vidéo (assumer que toutes les vidéos ont la même résolution)
fps = caps[0].get(cv2.CAP_PROP_FPS)
frame_width = int(caps[0].get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(caps[0].get(cv2.CAP_PROP_FRAME_HEIGHT))

# Créer un écrivain vidéo pour le montage de sortie
fourcc = cv2.VideoWriter_fourcc(*'XVID')
output_dir = 'C:/Users/Admin/Desktop/Nouveau dossier/videos'  # Assure-toi que ce répertoire existe
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

out = cv2.VideoWriter(os.path.join(output_dir, 'output_video.avi'), fourcc, fps, (frame_width, frame_height))

# Vérifier si l'écrivain vidéo est bien ouvert
if not out.isOpened():
    print("Erreur: Impossible d'ouvrir le fichier vidéo pour l'écriture.")
    exit()

# Traitement des vidéos
while True:
    frames = []
    total_probs = []  # Liste des probabilités totales pour chaque vidéo

    



    for cap in caps:
        ret, frame = cap.read()
        if not ret:
            frames.append(None)
            total_probs.append(0)  # Probabilité totale nulle si la vidéo est terminée
        else:
            # Appliquer YOLO sur la frame
            results = model(frame)
            total_prob = 0

            # Parcourir les résultats et calculer la somme des probabilités pour les objets 'person'
            for result in results:
                for obj in result.boxes:
                    for cls, prob, bbox in zip(obj.cls, obj.conf, obj.xyxy):
                        if cls == 1:  # Classe 0 correspond à 'person' dans YOLO
                            total_prob += prob

            frames.append(frame)
            total_probs.append(total_prob)

    # Si une des vidéos est terminée, arrêter le traitement
    if any(frame is None for frame in frames):
        break

    # Sélectionner la vidéo avec la probabilité totale maximale de personnes
    max_index = total_probs.index(max(total_probs))
    output_frame = frames[max_index]  # La frame de la vidéo avec la probabilité maximale

    # Écrire la frame sélectionnée dans la vidéo de sortie
    out.write(output_frame)

    # Afficher la vidéo en temps réel (optionnel)
    cv2.imshow('Montage', output_frame)
    for _ in range(20):
        
        for i in range(len(caps)):
            ret, frame = caps[i].read()
            if(ret and i== max_index):
                out.write(frame)
    
    # Arrêter le traitement si la touche 'q' est pressée
    if cv2.waitKey(1) & 0xFF == 27:
        break

# Libérer les ressources
for cap in caps:
    cap.release()
out.release()
cv2.destroyAllWindows()
