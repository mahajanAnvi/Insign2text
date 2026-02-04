import tensorflow as tf

# Load the existing model
model = tf.keras.models.load_model("keras_model.h5")

# Save it again in a compatible format
model.save("keras_model_fixed.h5")

print("Model has been re-saved successfully as keras_model_fixed.h5")
