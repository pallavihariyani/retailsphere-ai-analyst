
from app.database.executor import execute_sql
from app.database.validator import validate_sql
from app.agents.sql_corrector import SQLCorrector


def execute_with_correction(
    question: str,
    sql: str,
    max_corrections: int = 2
):
    current_sql = sql
    corrector = None

    for attempt in range(max_corrections + 1):

        # Step 1: Validate SQL separately.
        # Never send unsafe SQL to the LLM for correction.
        try:
            validate_sql(current_sql)
        except ValueError as error:
            return {
                "status": "error",
                "sql": current_sql,
                "correction_attempts": attempt,
                "message": f"SQL validation failed: {error}"
            }

        # Step 2: Execute SQL
        try:
            results = execute_sql(current_sql)

            return {
                "status": "success",
                "sql": current_sql,
                "correction_attempts": attempt,
                "results": results
            }

        except Exception as error:

            print(f"\nSQL execution failed: {error}")

            if attempt == max_corrections:
                return {
                    "status": "error",
                    "sql": current_sql,
                    "correction_attempts": attempt,
                    "message": str(error)
                }

            # Initialize corrector only when needed
            if corrector is None:
                corrector = SQLCorrector()

            print(f"\nAttempting SQL correction: {attempt + 1}")

            try:
                current_sql = corrector.correct(
                    question=question,
                    sql=current_sql,
                    error=str(error)
                )
            except Exception as correction_error:
                return {
                    "status": "error",
                    "sql": current_sql,
                    "correction_attempts": attempt,
                    "message": f"SQL correction failed: {correction_error}"
                }

    return {
        "status": "error",
        "message": "SQL execution failed."
    }
