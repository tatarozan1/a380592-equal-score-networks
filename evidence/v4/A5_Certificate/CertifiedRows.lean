import TwistedProjection
namespace A380592.Certificate
set_option maxRecDepth 6000
set_option maxHeartbeats 0
def rows12 : List Row := [(8161,2705), (11833,8763), (12241,7934), (13873,8150), (14281,11551), (15913,12682), (16729,7336), (17137,934), (19993,2542), (20809,12871), (22441,9110), (24481,5284), (24889,24132), (26113,13088), (27337,23965), (32233,8022)]
def value12 : Nat := 22118931088839191026886066750466929317175259380715
def bound12 : Nat := 3^132
theorem accepted12 : check value12 bound12 rows12 = true := by decide
theorem fixture_width12 : ∀ i : Fin 12, 3 * incidence (fixtures 12) i < 2 * 34 := by decide
theorem conditional12 (h : claims (count (fixtures 12) (0 : Fin 12)) rows12) :
    count (fixtures 12) (0 : Fin 12) = value12 := by
  apply sound value12 bound12 _ rows12 accepted12
  · exact le_trans (count_upper _ _) (by decide)
  · exact h
#print axioms accepted12
#print axioms conditional12
def rows13 : List Row := [(6917,928), (7411,5744), (8893,5638), (13339,7610), (14327,11283), (14821,14587), (15809,333), (17291,17259), (18773,9849), (19267,13335), (20749,9968), (21737,18373), (26183,17961), (29147,5670), (29641,27838), (31123,20020)]
def value13 : Nat := 246478335656030570227917943621370868718143697123978627108521
def bound13 : Nat := 2957513492717452966803434053548436873238011720095907971072000000
theorem accepted13 : check value13 bound13 rows13 = true := by decide
theorem fixture_width13 : ∀ i : Fin 13, 3 * incidence (fixtures 13) i < 2 * 38 := by decide
theorem conditional13
    (b : count (fixtures 13) (0 : Fin 13) ≤ bound13)
    (h : claims (count (fixtures 13) (0 : Fin 13)) rows13) :
    count (fixtures 13) (0 : Fin 13) = value13 :=
  sound value13 bound13 _ rows13 accepted13 b h
#print axioms accepted13
#print axioms conditional13
end A380592.Certificate
