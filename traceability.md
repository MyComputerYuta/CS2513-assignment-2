# Traceability table

Student name: Yuci Ma

Student number: 125121549

List the names of every test that checks each requirement. Every requirement must have at least one test.

| Requirement | Tests |
| --- | --- |
| R1 | test_loan_error_inherits_exception |
| R2 | test_non_string_item_id_raises_type_error |
|    | test_non_string_title_raises_type_error |
|    | test_empty_item_id_raises_value_error |
|    | test_empty_title_raises_value_error |
|    | test_all_space_item_id_raises_value_error |
|    | test_all_space_title_raises_value_error |
| R3 | test_item_id_is_read_only |
|    | test_title_setter_uses_constructor_validation |
| R4 | test_new_book_is_not_on_loan |
|    | test_is_on_loan_defauts_to_false |
|    | test_is_on_loan_read_only |
| R5 | test_borrow_day_raises_type_error |
|    | test_borrow_day_raises_value_error |
|    | test_borrow_is_on_loan_true |
|    | test_borrow_not_on_loan |
| R6 | test_return_item_day_raises_type_error |
|    | test_return_item_day_raises_value_error |
|    | test_return_item_is_on_loan_false |
|    | test_return_item_not_on_loan |
|    | test_return_item_fine_has_two_decimal_places |
|    | test_return_item_day_earlier_than_borrow_raise_value_error |
| R7 | test_book_returned_in_loan_time_has_no_fine |
|    | test_dvd_returned_in_loan_time_has_no_fine |
| R8 | test_non_string_author_raises_type_error |
|    | test_empty_author_raises_value_error |
|    | test_all_space_author_raises_value_error |
|    | test_book_inherits_library_item |
| R9 | test_book_returned_one_day_late_is_fined_20_cent |
|    | test_book_just_below_loan_fine_cap_is_4_euro_80_cent |
|    | test_book_loan_fine_cap_is_5_euro |
| R10 | test_dvd_runtime_is_integer |
|    | test_dvd_runtime_is_from_1_to_600_inclusive |
| R11 | test_dvd_returned_one_day_late_is_fined_1_euro |
|    | test_dvd_just_below_loan_fine_cap_is_9_euro |
|    | test_dvd_loan_fine_cap_is_10_euro |
| R12 | test_dvd_str_format |
|    | test_book_str_format |
| R13 |  |

## Assumptions for R13 (renewal)

State each decision you made about renewal, and the tests that check it.

| Assumption | Tests |
| --- | --- |
| renew item must be on loan or will raise a loan error| test_renew_not_on_loan |
|when returned, should calculate fine with loan*(renew times + 1)|test_book_returned_in_29_days_renewed_once_should_be_fined_20_cent
test_dvd_returned_in_15_days_renewed_once_should_be_fined_1_euro|
