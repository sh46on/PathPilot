from django import template

register = template.Library()

@register.filter
def avg_rating(reviews):
    if reviews.exists():
        return round(sum([review.rating for review in reviews]) / reviews.count())
    return 0