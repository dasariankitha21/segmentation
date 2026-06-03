from src.segmentation import run_pipeline


if __name__ == '__main__':
    df_result = run_pipeline(
        input_path='data/Mall_Customers.csv',
        output_path='data/clustered_customers.csv',
        n_clusters=5,
        random_state=42,
    )
    print('Generated data/clustered_customers.csv successfully.')
    print(df_result.head().to_string(index=False))
