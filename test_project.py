import pytest , project , requests,bs4
r = project.is_online()

def test_is_oline():
    assert type(project.is_online()) == tuple
    assert type(project.is_online()[0]) == requests.Response
    assert type(project.is_online()[1]) == int


def test_get_list_of_articles():
    assert len(project.get_list_of_articles(r[0])) == 5
    with pytest.raises(TypeError):
        project.get_list_of_articles()


def test_get_list_dict_art():
    assert len(project.get_list_dict_art(project.get_list_of_articles(r[0]))) == 5
    assert project.get_list_dict_art(project.get_list_of_articles(r[0]))[0]["link_art"].startswith(("https","http")) == True

def test_send_text_to_whatsapp():
    with pytest.raises(TypeError):
        project.send_text_to_whatsapp()
