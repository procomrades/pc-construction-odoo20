"""A board and an edge band are products, because they are bought and cut.

A parallel catalogue would mean two places to maintain one price, and phase
2's manufacturing orders can only consume something that is stocked.
"""

from odoo.exceptions import ValidationError
from odoo.tests import TransactionCase, tagged
from odoo.tools import float_compare, float_is_zero


@tagged('post_install', '-at_install')
class TestBoardProduct(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.Product = cls.env['product.template']

    def _board(self, price, length, width, grain=False):
        return self.Product.create({
            'name': 'Test board',
            'kitchen_material_type': 'board',
            'kitchen_sheet_length': length,
            'kitchen_sheet_width': width,
            'kitchen_board_thickness': 18.0,
            'kitchen_has_grain': grain,
            'standard_price': price,
        })

    def _edge_band(self, price):
        return self.Product.create({
            'name': 'Test band',
            'kitchen_material_type': 'edge_band',
            'standard_price': price,
        })

    # --- rates ----------------------------------------------------------

    def test_rate_per_m2_derives_from_the_sheet_price(self):
        board = self._board(price=12.300, length=2440.0, width=1220.0)
        # 2.9768 m2 per sheet -> 12.300 / 2.9768 = 4.132 KWD/m2
        self.assertEqual(
            float_compare(board.kitchen_rate_per_m2, 4.132, precision_digits=3), 0)

    def test_a_product_that_is_not_a_kitchen_material_has_no_rate(self):
        # The zero-area case the compute has to survive. A board with no sheet
        # size is refused outright by the constraint below, so this - not a
        # sizeless board - is the reachable way in.
        plain = self.Product.create({'name': 'Plain', 'standard_price': 9.0})
        self.assertTrue(float_is_zero(plain.kitchen_rate_per_m2, precision_digits=3))
        self.assertTrue(float_is_zero(plain.kitchen_rate_per_m, precision_digits=3))

    def test_a_board_must_carry_a_sheet_size(self):
        with self.assertRaises(ValidationError):
            self._board(price=12.300, length=0.0, width=1220.0)

    def test_an_edge_band_needs_no_sheet_size(self):
        band = self._edge_band(price=0.450)
        self.assertEqual(
            float_compare(band.kitchen_rate_per_m, 0.450, precision_digits=3), 0)

    # --- does a panel fit the sheet -------------------------------------

    def test_a_panel_within_the_sheet_fits(self):
        board = self._board(price=12.300, length=2440.0, width=1220.0)
        self.assertTrue(board._kitchen_fits(2400, 600, 'length'))

    def test_a_panel_longer_than_the_sheet_does_not_fit(self):
        board = self._board(price=12.300, length=2440.0, width=1220.0)
        self.assertFalse(board._kitchen_fits(2500, 600, 'length'))

    def test_a_grainless_panel_may_be_rotated_to_fit(self):
        board = self._board(price=12.300, length=2440.0, width=1220.0)
        self.assertTrue(board._kitchen_fits(1300, 600, 'none'))

    def test_a_grain_locked_panel_may_not_be_rotated(self):
        # Grained board: the row asks for the grain along the length, and
        # turning the panel would run it across a visible face.
        board = self._board(price=12.300, length=2440.0, width=1220.0,
                            grain=True)
        self.assertFalse(board._kitchen_fits(600, 1300, 'length'))

    def test_a_panel_on_a_board_with_no_grain_may_be_rotated(self):
        # Same row, plain board. There is no grain to run the wrong way, so
        # the row's request is asking for nothing and the panel yields.
        board = self._board(price=12.300, length=2440.0, width=1220.0)
        self.assertTrue(board._kitchen_fits(600, 1300, 'length'))

    def test_the_fit_check_answers_on_a_variant_too(self):
        # The cabinet's board_id is a product.product, and _inherits delegates
        # fields but not methods, so the variant needs its own way in.
        board = self._board(price=12.300, length=2440.0, width=1220.0)
        self.assertTrue(board.product_variant_id._kitchen_fits(2400, 600, 'length'))

    # --- the seeded house materials -------------------------------------

    def test_the_seeded_materials_are_usable_as_boards(self):
        board = self.env.ref('pc_kitchen_catalog.board_mfc_18_white')
        self.assertEqual(board.kitchen_material_type, 'board')
        self.assertEqual(
            float_compare(board.kitchen_sheet_area_m2, 2.9768, precision_digits=4), 0)
        self.assertTrue(
            self.env.ref('pc_kitchen_catalog.board_mfc_18_oak').kitchen_has_grain)

    def test_the_seeded_standard_points_at_the_seeded_edge_band(self):
        std = self.env.ref('pc_kitchen_catalog.standard_house_18mm')
        self.assertEqual(std.default_edge_band_id,
                         self.env.ref('pc_kitchen_catalog.edge_abs_08_white'))
