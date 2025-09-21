# Handle missing values
# Drop columns with too many missing values
threshold = 0.5  # Drop columns with >50% missing
df = df[df.columns[df.isnull().mean() < threshold]]

# Fill missing values for important columns
df['journal'] = df['journal'].fillna('Unknown')
df['publish_time'] = df['publish_time'].fillna('1900-01-01')

# Convert publish_time to datetime
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')

# Extract year
df['year'] = df['publish_time'].dt.year

# Create abstract word count column
df['abstract_word_count'] = df['abstract'].fillna('').apply(lambda x: len(str(x).split()))
