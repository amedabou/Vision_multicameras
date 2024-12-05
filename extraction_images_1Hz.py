import cv2
import os

def extract_frames_every_second(video_path, output_path, start_frame=0, end_frame=None):
    """
    Extrait une frame toutes les secondes depuis une vidéo entre les frames spécifiées.
    
    Args:
        video_path (str): Chemin de la vidéo d'entrée.
        output_path (str): Répertoire où les frames seront enregistrées.
        start_frame (int): Frame de début pour l'extraction.
        end_frame (int): Frame de fin pour l'extraction (par défaut, jusqu'à la fin de la vidéo).
    """
    # Vérifier si le répertoire de sortie existe, sinon le créer
    if not os.path.exists(output_path):
        os.makedirs(output_path)

    # Ouvrir la vidéo
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"Erreur : Impossible d'ouvrir la vidéo {video_path}")
        return

    # Obtenir le framerate de la vidéo (nombre de frames par seconde)
    fps = int(cap.get(cv2.CAP_PROP_FPS))
    if fps <= 0:
        print("Erreur : Impossible d'obtenir le framerate.")
        cap.release()
        return

    # Calculer le nombre total de frames si end_frame n'est pas défini
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    if end_frame is None or end_frame > total_frames:
        end_frame = total_frames

    # Avancer à la frame de début
    cap.set(cv2.CAP_PROP_POS_FRAMES, start_frame)
    frame_number = start_frame
    extracted_frames = 0

    while frame_number < end_frame:
        ret, frame = cap.read()
        if not ret:
            print("Erreur de lecture ou fin de la vidéo atteinte.")
            break

        # Sauvegarder la frame si elle correspond à une seconde
        if (frame_number - start_frame) % fps == 0:
            frame_filename = os.path.join(output_path, f"frame_{frame_number:06d}.jpg")
            cv2.imwrite(frame_filename, frame)
            print(f"Frame {frame_number} enregistrée sous {frame_filename}")
            extracted_frames += 1

        frame_number += 1

    # Libérer les ressources
    cap.release()
    print(f"Extraction terminée. {extracted_frames} frames extraites.")