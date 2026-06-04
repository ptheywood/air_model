import pytest

from air_model.data.make_dataset import e_sat


class TestMakeDataset:
    def test_e_sat(self):
        """Call e_sat with a range of inputs, asserting that the output is as expected (using pytest.approx for floating point approximation)"""
        # T=0 essentially returns a1
        assert e_sat(0) == pytest.approx(611.21)
        assert e_sat(0, "water") == pytest.approx(611.21)
        assert e_sat(0, "ice") == pytest.approx(611.21)
        assert e_sat(0, "water", 600.0) == pytest.approx(600.0)

        # surface="ice" overrides parameters for a1, a3 and a4
        assert e_sat(0, "ice", 611.21) == pytest.approx(611.21)

        # test with some non zero values, where water vs ice defaults are different
        assert e_sat(1, "water") == pytest.approx(657.057727)
        assert e_sat(1, "ice") == pytest.approx(663.558474)
        assert e_sat(50, "water") == pytest.approx(12369.229)
        assert e_sat(50, "ice") == pytest.approx(19982.167)

        assert e_sat(-1, "water") == pytest.approx(568.218758)
        assert e_sat(-1, "ice") == pytest.approx(562.652317)
        assert e_sat(-50, "water") == pytest.approx(6.252900)
        assert e_sat(-50, "ice") == pytest.approx(3.937501)

        # Todo: how should the following edge case be handled? This currently raises a division by zero
        # assert e_sat(0, "water", a4=273.16) == pytest.approx(0)
