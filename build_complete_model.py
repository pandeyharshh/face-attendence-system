import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'

print("Building complete Facenet model...")

try:
    from deepface.modules import modeling
    
    print("Loading Facenet model via DeepFace...")
    model = modeling.build_model(task="facial_recognition", model_name="Facenet")
    
    print("Model loaded successfully!")
    print(f"Model type: {type(model)}")
    
    keras_model = model.model
    print(f"Keras model input shape: {keras_model.input_shape}")
    print(f"Keras model output shape: {keras_model.output_shape}")
    
    output_path = "models/facenet_keras.h5"
    backup_path = "models/facenet_keras_weights_only.h5"
    
    if os.path.exists(output_path):
        os.rename(output_path, backup_path)
        print(f"\nBacked up weights-only file to: {backup_path}")
    
    print(f"Saving complete model to: {output_path}")
    keras_model.save(output_path, save_format='h5')
    
    size = os.path.getsize(output_path) / (1024 * 1024)
    print(f"Saved model size: {size:.2f} MB")
    
    import tensorflow.keras as keras
    print("\nTesting saved model...")
    test_model = keras.models.load_model(output_path, safe_mode=False, compile=False)
    print("Model loads successfully!")
    
    print("\nComplete! facenet_keras.h5 now contains architecture + weights")
    
except Exception as e:
    print(f"\nError: {e}")
    import traceback
    traceback.print_exc()
