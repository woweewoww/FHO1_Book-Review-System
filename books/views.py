from rest_framework.views   import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Book
from .serializers import BookSerializer

class BookListView(APIView):

    def get(self, request):
        books      = Book.objects.all()
        serializer = BookSerializer(books, many=True)
        return Response({
            'count': books.count(),
            'books': serializer.data,
        }, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'message': 'Book added successfully.',
                'book':    serializer.data,
            }, status=status.HTTP_201_CREATED)

        return Response({
            'message': 'Validation failed.',
            'errors':  serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)

class BookDetailView(APIView):

    def _get_book(self, pk):
        try:
            return Book.objects.get(pk=pk), None
        except Book.DoesNotExist:
            return None, Response(
                {'message': f'Book with id={pk} not found.'},
                status=status.HTTP_404_NOT_FOUND,
            )

    def get(self, request, pk):
        book, err = self._get_book(pk)
        if err:
            return err
        serializer = BookSerializer(book)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, pk):
        book, err = self._get_book(pk)
        if err:
            return err
        title = book.title
        book.delete()
        return Response(
            {'message': f'"{title}" deleted successfully.'},
            status=status.HTTP_200_OK,
        )