from datasets import load_dataset

print("Loading dataset...")

dataset = load_dataset(
    "ai4bharat/IndicVoices",
    "hindi",
    split="valid",
    streaming=True
)

# Remove audio-related columns
dataset = dataset.remove_columns(["audio_filepath", "samples"])

sample = next(iter(dataset))

print("\n--- Transcript ---")
print(sample.get("text"))

print("\n--- Speaker Info ---")
print("Gender:", sample.get("gender"))
print("Age Group:", sample.get("age_group"))
print("State:", sample.get("state"))
print("District:", sample.get("district"))
print("Area:", sample.get("area"))
print("Occupation:", sample.get("occupation"))