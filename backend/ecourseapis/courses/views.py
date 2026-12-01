from rest_framework import viewsets, generics, filters
from rest_framework.decorators import action
from rest_framework.response import Response

from courses import serializers, pagiantors
from courses.models import Category, Course, Lesson
from courses.pagiantors import CoursePaginatior


class CategoryViewSet(viewsets.ViewSet, generics.ListAPIView):
    queryset = Category.objects.filter(active=True)
    serializer_class = serializers.CategorySerializer

class CourseViewSet(viewsets.ViewSet, generics.ListAPIView):
    queryset = Course.objects.filter(active=True)
    serializer_class = serializers.CourseSerializer
    pagination_class = pagiantors.CoursePaginatior
    filter_backends = [filters.SearchFilter]
    search_fields = ['subject', '=category__id']
    ordering = ['-id']

    def get_queryset(self):
        query = self.queryset

        q = self.request.query_params.get('q')
        if q:
            query = query.filter(subject__icontains=q)

        cate_id = self.request.query_params.get('category_id')
        if cate_id:
            query = query.filter(category_id=cate_id)

        return query

    @action(methods=['get'], url_path='lessons', detail=True)
    def get_lessons(self, request, pk):
        lessons = self.get_object().lesson_set.filter(active=True)

        return Response(serializers.LessonSerializer(lessons, many=True).data)

class LessonViewSet(viewsets.ViewSet, generics.RetrieveAPIView):
    queryset = Lesson.objects.prefetch_related('tags').filter(active=True)
    serializer_class = serializers.LessonDetailSerializer

    @action(methods=['get'], url_path='comment', detail=True)
    def get_comment(self,request, pk):
        comments = self.get_object().comment_set.select_related('user').filter(active=True)

        return Response(serializers.CommentSerializer(comments, many=True).data)
