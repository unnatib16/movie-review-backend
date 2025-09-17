from rest_framework import generics
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Movie, Review
from .serializers import MovieSerializer, ReviewSerializer

# Get all movies OR create a new movie
class MovieListCreateView(generics.ListCreateAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer


# Get details of one movie
class MovieDetailView(generics.RetrieveAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer


# Add a review for a movie
@api_view(['POST'])
def add_review(request, pk):
    try:
        movie = Movie.objects.get(pk=pk)
    except Movie.DoesNotExist:
        return Response({"error": "Movie not found"}, status=404)

    serializer = ReviewSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(movie=movie)
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)
