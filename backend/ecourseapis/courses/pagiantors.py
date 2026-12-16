from rest_framework.pagination import PageNumberPagination

class CoursePaginatior(PageNumberPagination):
    page_size = 8
    page_query_param = 'page'

class CommentPaginatior(PageNumberPagination):
    page_size = 5