# Loyiha: DRF Pagination va Rate Limiting (Throttling) API
# Muallif: Omonboyeva Kumushoy Maqsud qizi (1004-guruh, 10-sinf)

from rest_framework.views import APIView
from rest_framework.response import Response
from .pagination import StandardNewsPagination
from .throttles import BurstAnonThrottle, SustainedUserThrottle

SAMPLE_NEWS = [{"id": i, "title": f"IT Yangilik #{i}", "views": i * 37} for i in range(1, 46)]

class NewsListView(APIView):
    throttle_classes = [BurstAnonThrottle, SustainedUserThrottle]

    def get(self, request):
        paginator = StandardNewsPagination()
        page = paginator.paginate_queryset(SAMPLE_NEWS, request)
        return paginator.get_paginated_response(page)
