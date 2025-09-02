import dlt
from dlt.sources.helpers.rest_client import RESTClient
from dlt.sources.helpers.rest_client.paginators import HeaderLinkPaginator

API_BASE = "https://jaffle-shop.scalevector.ai/api/v1"
client = RESTClient(base_url=API_BASE, paginator=HeaderLinkPaginator())

@dlt.resource(name="customers", parallelized=True, write_disposition="replace")
def customers():
    for page in client.paginate("/customers"):
        yield page

@dlt.resource(name="products", parallelized=True, write_disposition="replace")
def products():
    for page in client.paginate("/products"):
        yield page

@dlt.source
def jaffle_api():
    return(customers, products)

if __name__ == "__main__":
    pipeline = dlt.pipeline(
        pipeline_name="jaffle-shop",
        destination="duckdb",
        dataset_name="jaffle",
        dev_mode=True
    )
    info = pipeline.run(jaffle_api())
    print("Pipeline finished:", info)