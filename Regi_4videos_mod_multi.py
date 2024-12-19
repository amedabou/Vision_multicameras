import cv2
from ultralytics import YOLO
import os
import numpy as np

# Charger le modèle YOLOv8 pré-entraîné
model = YOLO('best.pt')

# Liste des vidéos à traiter
videos = [
    "C:/Users/Admin/Desktop/Nouveau dossier/videos/video1.mp4",
    "C:/Users/Admin/Desktop/Nouveau dossier/videos/video2.mp4",
    "C:/Users/Admin/Desktop/Nouveau dossier/videos/video3.mp4",
    "C:/Users/Admin/Desktop/Nouveau dossier/videos/video4.mp4"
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

mod = 1
jjj=0
while True:
    frames = []
    probs = []  # Liste des probabilités totales pour chaque vidéo

    



    for cap in caps:
        ret, frame = cap.read()
        if not ret:
            frames.append(None)
            probs.append(0)  # Probabilité totale nulle si la vidéo est terminée
        else:
            # Appliquer YOLO sur la frame
            results = model(frame)
            total_prob = 0

            # Parcourir les résultats et calculer la somme des probabilités pour les objets 'person'
            for result in results:
                for obj in result.boxes:
                    for cls, prob, bbox in zip(obj.cls, obj.conf, obj.xyxy):
                        if cls == 1 :  # Classe 0 correspond à 'person' dans YOLO
                            total_prob += prob
                

            frames.append(frame)
            probs.append(total_prob)

    # Si une des vidéos est terminée, arrêter le traitement
    if any(frame is None for frame in frames):
        break
    
    if(mod == 0):
        max_index = probs.index(max(probs))
        output_frame = frames[max_index]
        frame = cv2.resize(frame, (frame_width, frame_height))
        out.write(output_frame)
        #cv2.imshow('Montage', output_frame)
        for _ in range(20):
            
            for i in range(len(caps)):
                ret, frame = caps[i].read()
                if(ret and i== max_index):
                    frame = cv2.resize(frame, (frame_width, frame_height))
                    out.write(frame)


    elif(mod == 1):
        indexs=[i for i in range(len(frames)) if probs[i]>0.5]
        if(indexs==[]):
            indexs=range(len(frames))

        frames = [frames[i] for i in indexs]
        if(len(frames)==1):
            frame = cv2.resize(frames[0], (frame_width, frame_height))
            out.write(frame)
        elif(len(frames)==2):
            frame = cv2.hconcat(frames)
            frame = cv2.resize(frame, (frame_width, frame_height))
            out.write(frame)
        elif(len(frames)==3):
            frame1 = cv2.hconcat([frames[0], frames[1]])
            Dark_image = np.zeros_like(frames[2])
            frame2 = cv2.hconcat([frames[2],Dark_image])
            frame = cv2.vconcat([frame1,frame2])
            frame = cv2.resize(frame, (frame_width, frame_height))
            out.write(frame)
        elif(len(frames)==4):
            frame1 = cv2.hconcat([frames[0], frames[1]])
            frame2 = cv2.hconcat([frames[2], frames[3]])
            frame = cv2.vconcat([frame1, frame2])
            frame = cv2.resize(frame, (frame_width, frame_height))
            out.write(frame)
        else:
            print("error Mod1")

        for _ in range(20):
            frames=[]
            for cap in caps:
                ret, frame = cap.read()
                frames.append(frame)

            frames = [frames[i] for i in indexs]
            if(len(frames)==1):
                frame = cv2.resize(frames[0], (frame_width, frame_height))
                out.write(frame)
            elif(len(frames)==2):
                frame = cv2.hconcat(frames)
                frame = cv2.resize(frame, (frame_width, frame_height))
                out.write(frame)
            elif(len(frames)==3):
                frame1 = cv2.hconcat([frames[0], frames[1]])
                Dark_image = np.zeros_like(frames[2])
                frame2 = cv2.hconcat([frames[2],Dark_image])
                frame = cv2.vconcat([frame1,frame2])
                frame = cv2.resize(frame, (frame_width, frame_height))
                out.write(frame)
            elif(len(frames)==4):
                frame1 = cv2.hconcat([frames[0], frames[1]])
                frame2 = cv2.hconcat([frames[2], frames[3]])
                frame = cv2.vconcat([frame1, frame2])
                frame = cv2.resize(frame, (frame_width, frame_height))
                out.write(frame)
            else:
                print("error Mod1")
    

    # Arrêter le traitement si la touche 'q' est pressée
    if cv2.waitKey(1) & 0xFF == 27:
        break

# Libérer les ressources
for cap in caps:
    cap.release()
out.release()
cv2.destroyAllWindows()
