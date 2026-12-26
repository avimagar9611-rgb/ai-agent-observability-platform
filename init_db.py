
from database import Base, engine
from sqlalchemy import inspect, text

# Import all models so SQLAlchemy registers their tables
from app.models.trace import Trace
from app.models.evaluation import Evaluation
from app.models.llm_evaluation import LlmEvaluation
from app.models.rag_evaluation import RagEvaluation


def create_tables():
    try:
        Base.metadata.create_all(bind=engine)
                # Safely migrate existing traces table
        columns = {
            column["name"]
            for column in inspect(engine).get_columns("traces")
        }

        if "retrieved_chunks" not in columns:
            with engine.begin() as connection:
                connection.execute(
                    text("""
                        ALTER TABLE traces
                        ADD COLUMN retrieved_chunks JSON
                        NOT NULL DEFAULT '[]'
                    """)
                )

            print("Added retrieved_chunks column successfully!")
        else:
            print("retrieved_chunks column already exists.")

        print("All database tables created successfully!")

        print("\nRegistered tables:")
        for table_name in Base.metadata.tables.keys():
            print(f"- {table_name}")

    except Exception as error:
        print("Database table creation failed!")
        print(type(error).__name__, error)


if __name__ == "__main__":
    create_tables()
