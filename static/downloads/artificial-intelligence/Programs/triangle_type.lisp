; Common Lisp exam example
(defun triangle-type (a b c)
  (cond ((or (<= a 0) (<= b 0) (<= c 0)
             (<= (+ a b) c)
             (<= (+ a c) b)
             (<= (+ b c) a)) "Not a triangle")
        ((and (= a b) (= b c)) "Equilateral")
        ((or (= a b) (= b c) (= a c)) "Isosceles")
        (t "Scalene")))

(format t "Enter three numeric sides: ")
(let ((a (read)) (b (read)) (c (read)))
  (format t "~A~%" (triangle-type a b c)))
