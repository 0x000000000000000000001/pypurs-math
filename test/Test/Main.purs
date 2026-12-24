module Test.Main where

import Prelude

import Effect (Effect)
import Math (abs, atan2, ceil, cos, e, exp, floor, log, max, min, pi, pow, remainder, round, sin, sqrt)
import Test.Assert (assert, assertEqual)

approx :: Number -> Number -> Boolean
approx a b = abs (a - b) < 1.0e-9

main :: Effect Unit
main = do
  assert (approx (sin (pi / 2.0)) 1.0)
  assert (approx (cos pi) (-1.0))
  assert (approx (sqrt 9.0) 3.0)
  assert (approx (pow 2.0 10.0) 1024.0)
  assert (approx (log e) 1.0)
  assert (approx (exp 1.0) e)
  assert (approx (atan2 1.0 1.0) (pi / 4.0))
  assertEqual { actual: floor 3.7, expected: 3.0 }
  assertEqual { actual: ceil 3.2, expected: 4.0 }
  assertEqual { actual: round 3.5, expected: 4.0 }
  assertEqual { actual: max 2.0 5.0, expected: 5.0 }
  assertEqual { actual: min 2.0 5.0, expected: 2.0 }
  assert (approx (remainder 7.5 2.0) 1.5)
