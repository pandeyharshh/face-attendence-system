import sys
import traceback

with open('startup_log.txt', 'w') as log:
    def log_print(msg):
        print(msg)
        log.write(msg + '\n')
        log.flush()

    log_print("Testing attendance.py startup...")

    try:
        # Test imports
        log_print("1. Testing imports...")
        from tkinter import *
        import cv2
        import pymysql
        log_print("   [OK] Basic imports OK")
        
        # Test database connection
        log_print("2. Testing database connection...")
        conn = pymysql.connect(host='localhost', user='root', password='', database='recognition')
        log_print("   [OK] Database connection OK")
        conn.close()
        
        # Test model loading
        log_print("3. Testing model loading...")
        from extract_embeddings import Extract_Embeddings
        embedding_obj = Extract_Embeddings(model_path='models/facenet_keras.h5')
        embedding_model = embedding_obj.load_model()
        log_print("   [OK] FaceNet model loaded OK")
        
        # Test cascade
        log_print("4. Testing face cascade...")
        face_cascade = cv2.CascadeClassifier("models/haarcascade_frontalface_default.xml")
        log_print("   [OK] Face cascade loaded OK")
        
        # Test antispoofing model
        log_print("5. Testing antispoofing model...")
        import tensorflow.keras as keras
        from tensorflow.keras.models import model_from_json
        
        keras.config.enable_unsafe_deserialization()
        json_file = open('antispoofing_models/finalyearproject_antispoofing_model_mobilenet.json','r')
        loaded_model_json = json_file.read()
        json_file.close()

        # Sanitize JSON config for Keras 3 compatibility
        import json
        model_config = json.loads(loaded_model_json)
        
        # Function to recursively sanitize layers
        def sanitize_layers(layers):
            for layer in layers:
                if layer['class_name'] == 'DepthwiseConv2D':
                    if 'groups' in layer['config']:
                        del layer['config']['groups']
                # Check for nested layers (e.g. in Functional model)
                if 'layers' in layer:
                    sanitize_layers(layer['layers'])
                    
        if 'layers' in model_config['config']:
            sanitize_layers(model_config['config']['layers'])
            
        modified_json_str = json.dumps(model_config)
        
        # Register "Functional" as Model to suppress the "Could not locate class 'Functional'" error
        try:
            from tensorflow.keras.models import Model
        except ImportError:
            from keras.models import Model

        # Try to register custom object using available method
        try:
            # Keras 3
            keras.saving.get_custom_objects().update({'Functional': Model})
        except AttributeError:
            try:
                # Legacy Keras / tf.keras
                keras.utils.get_custom_objects().update({'Functional': Model})
            except AttributeError:
                print("[WARN] Could not find get_custom_objects to register Functional model class")
        
        liveness_model = model_from_json(modified_json_str)
        liveness_model.load_weights('antispoofing_models/finalyearproject_antispoofing_model_74-0.986316.h5')
        log_print("   [OK] Antispoofing model loaded OK")
        
        log_print("\n[SUCCESS] All components loaded successfully!")
        log_print("\nNow testing GUI - a window should appear...")
        
        # Test Tkinter window
        face = Tk()
        face.title("Login Test")
        face.geometry("300x200")
        Label(face, text="If you see this, Tkinter works!").pack()
        log_print("   [OK] Tkinter window created - CHECK YOUR SCREEN!")
        # Use update() instead of mainloop() to verify creation without blocking indefinitely if successful
        face.update()
        log_print("   [OK] Tkinter update() successful")
        # face.mainloop() # Verify we get here
        
    except Exception as e:
        log_print(f"\n[ERROR] Error occurred: {e}")
        traceback.print_exc(file=log)
        sys.exit(1)
