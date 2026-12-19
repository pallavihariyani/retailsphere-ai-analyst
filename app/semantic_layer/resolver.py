
from app.semantic_layer.definitions import (
    METRICS,
    DIMENSIONS,
    TABLES,
    RELATIONSHIPS
)


class SemanticResolver:

    def resolve(self, query):

        metric_name = query.metric
        dimension_name = query.dimension

        # Find metric definition
        metric = METRICS.get(metric_name)

        # Find dimension definition
        dimension = DIMENSIONS.get(dimension_name)

        if not metric:
            return {
                "status": "error",
                "message": f"Metric '{metric_name}' is not defined."
            }

        if not dimension and dimension_name != "general":
            return {
                "status": "error",
                "message": f"Dimension '{dimension_name}' is not defined."
            }

        required_tables = set(metric["tables"])

        if dimension:
            required_tables.add(dimension["table"])

        return {
            "status": "success",
            "metric": metric_name,
            "metric_definition": metric,
            "dimension": dimension_name,
            "dimension_definition": dimension,
            "required_tables": sorted(required_tables),
            "relationships": RELATIONSHIPS,
            "time_period": query.time_period,
            "limit": query.limit
        }
