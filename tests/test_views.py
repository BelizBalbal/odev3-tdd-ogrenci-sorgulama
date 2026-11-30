"""Görünüm testleri: tarayıcı açmadan Django yanıtlarını denetler.

Sayfa stdlib HTMLParser ile ayrıştırılır; böylece kontroller öznitelik
sırasına veya yerleşime değil, README'deki ortak kimliklere dayanır.
"""
from html.parser import HTMLParser


class _ElementCollector(HTMLParser):
    """Yanıttaki öğeleri etiket adı ve öznitelikleriyle toplar."""

    def __init__(self):
        super().__init__()
        self.elements = []
        self._open = []

    def handle_starttag(self, tag, attrs):
        element = {"tag": tag, "attrs": dict(attrs), "text": ""}
        self.elements.append(element)
        self._open.append(element)

    def handle_endtag(self, tag):
        for index in range(len(self._open) - 1, -1, -1):
            if self._open[index]["tag"] == tag:
                del self._open[index:]
                break

    def handle_data(self, data):
        for element in self._open:
            element["text"] += data


def parse_page(response):
    collector = _ElementCollector()
    collector.feed(response.content.decode("utf-8"))
    return collector.elements


def element_by_id(elements, element_id):
    matches = [e for e in elements if e["attrs"].get("id") == element_id]
    return matches[0] if matches else None


def test_s1_page_heading(client):
    response = client.get("/")

    assert response.status_code == 200
    assert "Öğrenci Sorgulama" in response.content.decode("utf-8")


def test_s1_page_has_get_search_form(client):
    elements = parse_page(client.get("/"))

    forms = [e for e in elements if e["tag"] == "form"]
    assert len(forms) == 1
    assert forms[0]["attrs"].get("method", "get").lower() == "get"


def test_s1_page_has_student_no_input(client):
    elements = parse_page(client.get("/"))

    student_input = element_by_id(elements, "student-no")
    assert student_input is not None
    assert student_input["tag"] == "input"
    assert student_input["attrs"].get("name") == "student_no"
    assert student_input["attrs"].get("type") == "text"
    assert "required" not in student_input["attrs"]


def test_s1_page_has_search_button(client):
    elements = parse_page(client.get("/"))

    assert element_by_id(elements, "search-button") is not None


def test_s1_page_shows_guidance_message(client):
    elements = parse_page(client.get("/"))

    message = element_by_id(elements, "search-message")
    assert message is not None
    assert message["text"].strip() == "Öğrenci numarası giriniz."


def test_s1_page_has_no_result_card(client):
    response = client.get("/")

    assert response.status_code == 200
    assert element_by_id(parse_page(response), "student-result") is None


def assert_result_card(response, student_no, full_name):
    assert response.status_code == 200
    elements = parse_page(response)

    assert element_by_id(elements, "student-result") is not None
    assert element_by_id(elements, "result-student-no")["text"].strip() == student_no
    assert element_by_id(elements, "result-full-name")["text"].strip() == full_name
    assert element_by_id(elements, "search-message")["text"].strip() == "Öğrenci bulundu."


def test_s2_query_shows_ada_deniz(client):
    response = client.get("/", {"student_no": "20260001"})

    assert_result_card(response, "20260001", "Ada Deniz")


def test_s3_query_shows_ege_kaya(client):
    response = client.get("/", {"student_no": "20260002"})

    assert_result_card(response, "20260002", "Ege Kaya")


def test_s4_unknown_number_shows_not_found_without_card(client):
    response = client.get("/", {"student_no": "99999999"})

    assert response.status_code == 200
    elements = parse_page(response)
    assert element_by_id(elements, "search-message")["text"].strip() == "Öğrenci bulunamadı."
    assert element_by_id(elements, "student-result") is None


def test_s6_empty_query_shows_guidance_without_card(client):
    response = client.get("/", {"student_no": ""})

    assert response.status_code == 200
    elements = parse_page(response)
    assert (
        element_by_id(elements, "search-message")["text"].strip()
        == "Öğrenci numarası giriniz."
    )
    assert element_by_id(elements, "student-result") is None


def test_e1_surrounding_spaces_are_ignored(client):
    response = client.get("/", {"student_no": "  20260001  "})

    assert_result_card(response, "20260001", "Ada Deniz")


def test_e1_only_spaces_counts_as_empty_query(client):
    response = client.get("/", {"student_no": "   "})

    assert response.status_code == 200
    elements = parse_page(response)
    assert (
        element_by_id(elements, "search-message")["text"].strip()
        == "Öğrenci numarası giriniz."
    )
    assert element_by_id(elements, "student-result") is None
