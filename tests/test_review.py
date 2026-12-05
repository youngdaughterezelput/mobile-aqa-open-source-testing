def test_second_star_opens_review_modal(pages):
    shop = pages.shop()
    shop.open_first_image()
    shop.submit_second_star_review()

    modal = pages.review_modal()
    assert modal.is_visible()
    assert modal.message_is_visible()
    assert modal.confirm_button_is_visible()

    modal.confirm()
    assert modal.is_closed()
