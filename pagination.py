# Loyiha: DRF Pagination va Rate Limiting (Throttling) API
# Muallif: Omonboyeva Kumushoy Maqsud qizi (1004-guruh, 10-sinf)

from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response

class StandardNewsPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = "page_size"
    max_page_size = 50

    def get_paginated_response(self, data):
        return Response({
            "total_items": self.page.paginator.count,
            "total_pages": self.page.paginator.num_pages,
            "current_page": self.page.number,
            "results": data,
        })
