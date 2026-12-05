; Common Lisp exam example
(defun palindrome (items)
  (equal items (reverse items)))

(format t "~A~%" (palindrome '(A B A)))
(format t "~A~%" (palindrome '(A B C)))
