from insightify.data.loader import load_data
from insightify.insights.basic import basic_insight


def run_analysis(file_path):
    df = load_data(file_path)

    result = basic_insight(df)

    print("\n📊 Insightify Report\n")
    print(f"Rows: {result['rows']}")
    print(f"Columns: {result['columns']}\n")

    print("Columns:")
    for col in result["column_names"]:
        print(f"- {col}")
