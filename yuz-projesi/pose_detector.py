import cv2
import mediapipe as mp
import numpy as np

class PoseDetector:
    def __init__(self):
        self.mp_pose = mp.solutions.pose
        self.mp_hands = mp.solutions.hands
        self.mp_face_mesh = mp.solutions.face_mesh
        
        self.pose = self.mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5)
        self.hands = self.mp_hands.Hands(max_num_hands=2, min_detection_confidence=0.7)
        self.face_mesh = self.mp_face_mesh.FaceMesh(refine_landmarks=True, min_detection_confidence=0.5)
        
        self.mp_drawing = mp.solutions.drawing_utils

    def detect_pose(self, frame):
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        pose_results = self.pose.process(rgb_frame)
        hand_results = self.hands.process(rgb_frame)
        face_results = self.face_mesh.process(rgb_frame)
        
        pose_name = self._determine_pose(pose_results, hand_results, face_results)
        
        cv2.putText(frame, f"Pose: {pose_name}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        return frame, pose_name

    def _determine_pose(self, pose_results, hand_results, face_results):
        """Öncelik sırasına göre pozu belirle"""
        # En yeni ve özel pozları en üste alıyoruz
        if self._is_hands_on_head(pose_results, hand_results):
            return "hands_on_head"
        if self._is_nah_gesture(hand_results):
            return "nah_gesture"
        if self._is_raising_hand(pose_results, hand_results):
            return "raising_hand"
        if self._is_thinking(pose_results, hand_results, face_results):
            return "thinking"
        if self._is_tongue_out(face_results):
            return "tongue_out"
        if self._is_shocking(face_results):
            return "shocking"
        if self._is_smiling(face_results):
            return "smiling"
        return "default"

    def _is_hands_on_head(self, pose_results, hand_results):
        """İki elin de başın yanlarında veya üstünde olmasını algılar"""
        if not pose_results.pose_landmarks or not hand_results.multi_hand_landmarks:
            return False
        if len(hand_results.multi_hand_landmarks) < 2:
            return False
            
        nose = pose_results.pose_landmarks.landmark[0]
        l_ear = pose_results.pose_landmarks.landmark[7].y
        r_ear = pose_results.pose_landmarks.landmark[8].y
        ear_level = (l_ear + r_ear) / 2
        
        hands_on_head_count = 0
        for hand_landmarks in hand_results.multi_hand_landmarks:
            wrist = hand_landmarks.landmark[0]
            # Bilek kulak hizasından yukarıdaysa ve buruna yatayda yakınsa
            if wrist.y < ear_level + 0.1 and abs(wrist.x - nose.x) < 0.25:
                hands_on_head_count += 1
        return hands_on_head_count >= 2

    def _is_nah_gesture(self, hand_results):
        """Geleneksel Nah hareketi (baş parmak arada)"""
        if not hand_results.multi_hand_landmarks:
            return False
        for hand_landmarks in hand_results.multi_hand_landmarks:
            lm = hand_landmarks.landmark
            t_tip, i_k, m_k = lm[4], lm[6], lm[10]
            is_between_x = min(i_k.x, m_k.x) - 0.03 < t_tip.x < max(i_k.x, m_k.x) + 0.03
            is_near_y = abs(t_tip.y - (i_k.y + m_k.y) / 2) < 0.07
            fingers_closed = lm[8].y > lm[6].y and lm[12].y > lm[10].y
            if is_between_x and is_near_y and fingers_closed:
                return True
        return False
    import cv2
import mediapipe as mp
import numpy as np

class PoseDetector:
    def __init__(self):
        self.mp_pose = mp.solutions.pose
        self.mp_hands = mp.solutions.hands
        self.mp_face_mesh = mp.solutions.face_mesh
        
        self.pose = self.mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5)
        self.hands = self.mp_hands.Hands(max_num_hands=2, min_detection_confidence=0.7)
        self.face_mesh = self.mp_face_mesh.FaceMesh(refine_landmarks=True, min_detection_confidence=0.5)
        
        self.mp_drawing = mp.solutions.drawing_utils

    def detect_pose(self, frame):
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        pose_results = self.pose.process(rgb_frame)
        hand_results = self.hands.process(rgb_frame)
        face_results = self.face_mesh.process(rgb_frame)
        
        pose_name = self._determine_pose(pose_results, hand_results, face_results)
        
        cv2.putText(frame, f"Pose: {pose_name}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        return frame, pose_name

    def _determine_pose(self, pose_results, hand_results, face_results):
        """Öncelik sırasına göre pozu belirle"""
        # En yeni ve özel pozları en üste alıyoruz
        if self._is_hands_on_head(pose_results, hand_results):
            return "hands_on_head"
        if self._is_nah_gesture(hand_results):
            return "nah_gesture"
        if self._is_raising_hand(pose_results, hand_results):
            return "raising_hand"
        if self._is_thinking(pose_results, hand_results, face_results):
            return "thinking"
        if self._is_tongue_out(face_results):
            return "tongue_out"
        if self._is_shocking(face_results):
            return "shocking"
        if self._is_smiling(face_results):
            return "smiling"
        return "default"

    def _is_hands_on_head(self, pose_results, hand_results):
        """İki elin de başın yanlarında veya üstünde olmasını algılar"""
        if not pose_results.pose_landmarks or not hand_results.multi_hand_landmarks:
            return False
        if len(hand_results.multi_hand_landmarks) < 2:
            return False
            
        nose = pose_results.pose_landmarks.landmark[0]
        l_ear = pose_results.pose_landmarks.landmark[7].y
        r_ear = pose_results.pose_landmarks.landmark[8].y
        ear_level = (l_ear + r_ear) / 2
        
        hands_on_head_count = 0
        for hand_landmarks in hand_results.multi_hand_landmarks:
            wrist = hand_landmarks.landmark[0]
            # Bilek kulak hizasından yukarıdaysa ve buruna yatayda yakınsa
            if wrist.y < ear_level + 0.1 and abs(wrist.x - nose.x) < 0.25:
                hands_on_head_count += 1
        return hands_on_head_count >= 2

    def _is_nah_gesture(self, hand_results):
        """Geleneksel Nah hareketi (baş parmak arada)"""
        if not hand_results.multi_hand_landmarks:
            return False
        for hand_landmarks in hand_results.multi_hand_landmarks:
            lm = hand_landmarks.landmark
            t_tip, i_k, m_k = lm[4], lm[6], lm[10]
            is_between_x = min(i_k.x, m_k.x) - 0.03 < t_tip.x < max(i_k.x, m_k.x) + 0.03
            is_near_y = abs(t_tip.y - (i_k.y + m_k.y) / 2) < 0.07
            fingers_closed = lm[8].y > lm[6].y and lm[12].y > lm[10].y
            if is_between_x and is_near_y and fingers_closed:
                return True
        return False

    def _is_smiling(self, face_results):
        if not face_results.multi_face_landmarks: return False
        lm = face_results.multi_face_landmarks[0].landmark
        smile_val = lm[0].y - (lm[61].y + lm[291].y) / 2
        return smile_val > 0.03

    def _is_tongue_out(self, face_results):
        if not face_results.multi_face_landmarks: return False
        lm = face_results.multi_face_landmarks[0].landmark
        mouth_open = abs(lm[13].y - lm[14].y)
        face_height = abs(lm[152].y - lm[10].y)
        return 0.07 < (mouth_open / face_height) < 0.13

    def _is_shocking(self, face_results):
        if not face_results.multi_face_landmarks: return False
        lm = face_results.multi_face_landmarks[0].landmark
        ratio = abs(lm[13].y - lm[14].y) / abs(lm[152].y - lm[10].y)
        return ratio > 0.15

    def _is_raising_hand(self, pose_results, hand_results):
        if not pose_results.pose_landmarks or not hand_results.multi_hand_landmarks: return False
        nose_y = pose_results.pose_landmarks.landmark[0].y
        for h in hand_results.multi_hand_landmarks:
            if h.landmark[0].y < nose_y: return True
        return False

    def _is_thinking(self, pose_results, hand_results, face_results):
        if not face_results.multi_face_landmarks or not hand_results.multi_hand_landmarks: return False
        m = face_results.multi_face_landmarks[0].landmark[13]
        for h in hand_results.multi_hand_landmarks:
            tip = h.landmark[8]
            if np.sqrt((tip.x-m.x)**2 + (tip.y-m.y)**2) < 0.08: return True
        return False

    def release(self):
        self.pose.close()
        self.hands.close()
        self.face_mesh.close()

    def _is_tongue_out(self, face_results):
        if not face_results.multi_face_landmarks: return False
        lm = face_results.multi_face_landmarks[0].landmark
        mouth_open = abs(lm[13].y - lm[14].y)
        face_height = abs(lm[152].y - lm[10].y)
        return 0.07 < (mouth_open / face_height) < 0.13

    def _is_shocking(self, face_results):
        if not face_results.multi_face_landmarks: return False
        lm = face_results.multi_face_landmarks[0].landmark
        ratio = abs(lm[13].y - lm[14].y) / abs(lm[152].y - lm[10].y)
        return ratio > 0.15

    def _is_raising_hand(self, pose_results, hand_results):
        if not pose_results.pose_landmarks or not hand_results.multi_hand_landmarks: return False
        nose_y = pose_results.pose_landmarks.landmark[0].y
        for h in hand_results.multi_hand_landmarks:
            if h.landmark[0].y < nose_y: return True
        return False

    def _is_thinking(self, pose_results, hand_results, face_results):
        if not face_results.multi_face_landmarks or not hand_results.multi_hand_landmarks: return False
        m = face_results.multi_face_landmarks[0].landmark[13]
        for h in hand_results.multi_hand_landmarks:
            tip = h.landmark[8]
            if np.sqrt((tip.x-m.x)**2 + (tip.y-m.y)**2) < 0.08: return True
        return False

    def release(self):
        self.pose.close()
        self.hands.close()
        self.face_mesh.close()
