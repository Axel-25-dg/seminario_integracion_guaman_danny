from typing import Any, Callable, TypeVar

from fastapi import Query, Request

from app.domain.value_objects import Page

T = TypeVar("T")


class PageParams:
    def __init__(
        self,
        page: int = Query(
            1,
            ge=1,
            description="Número de página (empieza en 1)",
        ),
        page_size: int = Query(
            10,
            ge=1,
            le=100,
            description="Resultados por página (máx. 100)",
        ),
    ) -> None:
        self.page = page
        self.page_size = page_size


def paginated_response(
    page_result: Page[T],
    params: PageParams,
    request: Request,
    item_mapper: Callable[[T], Any] = lambda item: item,
) -> dict:
    def url_for_page(numero_pagina: int) -> str:
        return str(
            request.url.include_query_params(
                page=numero_pagina,
                page_size=params.page_size,
            )
        )

    hay_siguiente = (
        params.page * params.page_size < page_result.total
    )
    hay_anterior = params.page > 1

    return {
        "count": page_result.total,
        "next": (
            url_for_page(params.page + 1)
            if hay_siguiente
            else None
        ),
        "previous": (
            url_for_page(params.page - 1)
            if hay_anterior
            else None
        ),
        "results": [
            item_mapper(item) for item in page_result.items
        ],
    }
