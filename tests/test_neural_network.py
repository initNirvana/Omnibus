import numpy as np
import pytest

from omnibus.neural_network import back_propagate, convert, train

INPUTS = np.array([0.8, 2.0, 1.0])
TARGET = np.array([0.8 * np.cos(2.0), 0.8 * np.sin(2.0)])


def weights():
    rng = np.random.default_rng(1)
    return rng.normal(size=(3, 5)), rng.normal(size=(5, 2))


def downhill(synone, syntwo, array):
    """array(synone이나 syntwo)에 대한 -d(E^2 / 2)를 수치 미분으로 구한다."""

    def loss():
        return ((TARGET - convert(synone, syntwo, INPUTS)[1]) ** 2).sum() / 2

    slope = np.empty_like(array)
    h = 1e-5
    for index in np.ndindex(array.shape):
        value = array[index]
        array[index] = value + h
        above = loss()
        array[index] = value - h
        below = loss()
        array[index] = value
        slope[index] = (below - above) / (2 * h)
    return slope


def test_back_propagation_follows_numerical_gradient():
    synone, syntwo = weights()
    expected_one = downhill(synone, syntwo, synone)
    expected_two = downhill(synone, syntwo, syntwo)
    medout, output = convert(synone, syntwo, INPUTS)
    new_one, new_two = synone.copy(), syntwo.copy()
    rate = 1e-7  # 고친 syntwo로 sigma를 구하는 차이를 무시할 만큼 작게 한다
    back_propagate(new_one, new_two, INPUTS, medout, TARGET - output, rate)
    assert (new_one - synone) / rate == pytest.approx(expected_one, abs=1e-5)
    assert (new_two - syntwo) / rate == pytest.approx(expected_two, abs=1e-5)


def test_printed_sigmoid_is_not_the_gradient():
    # 원서 247쪽: sigmoid(i) <- 1 - (medin(i))^2
    synone, syntwo = weights()
    medin = INPUTS @ synone
    sigma = syntwo @ (TARGET - convert(synone, syntwo, INPUTS)[1])
    expected = downhill(synone, syntwo, synone)
    printed = np.outer(INPUTS, (1 - medin**2) * sigma)
    corrected = np.outer(INPUTS, (1 - np.tanh(medin) ** 2) * sigma)
    assert corrected == pytest.approx(expected, abs=1e-8)
    assert abs(printed - expected).max() > 0.1


def test_equal_weights_keep_medial_neurons_equal():
    # 원서 246쪽: 처음 값이 모두 같으면 쓸모 있게 배우지 못한다
    synone, syntwo = np.full((3, 5), 0.1), np.full((5, 2), 0.1)
    for _ in range(100):
        medout, output = convert(synone, syntwo, INPUTS)
        back_propagate(synone, syntwo, INPUTS, medout, TARGET - output, 0.01)
    assert np.ptp(synone, axis=1) == pytest.approx(0)
    assert np.ptp(syntwo, axis=0) == pytest.approx(0)


def test_learning_curve():
    # 원서 246쪽: 평균 오차가 50%에서 약 6%까지 줄어든다
    errors = train()[2]
    assert errors[:1000].mean() == pytest.approx(0.5, abs=0.1)
    assert errors[-1000:].mean() == pytest.approx(0.06, abs=0.03)


def test_seed_makes_training_repeatable():
    assert (train(trials=50, seed=3)[2] == train(trials=50, seed=3)[2]).all()
    assert (train(trials=50, seed=3)[2] != train(trials=50, seed=4)[2]).any()
