import pytest
from pages.blog import Blog

#test
@pytest.mark.blog
def test_blog_function(page):
    blog_obj = Blog(page)
    blog_obj.blog_function()
