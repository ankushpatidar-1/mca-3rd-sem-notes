; Common Lisp exam example
(defun factorial (n)
  (cond ((< n 0) (error "Use zero or a positive integer"))
        ((= n 0) 1)
        (t (* n (factorial (- n 1))))))

(format t "~A~%" (factorial 4))
