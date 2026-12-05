; Common Lisp exam example
(defun duplicate_entries (items)
  (cond ((null items) nil)
        ((member (car items) (cdr items) :test #'equal) t)
        (t (duplicate_entries (cdr items)))))

(format t "~A~%" (duplicate_entries '(A B A)))
(format t "~A~%" (duplicate_entries '(A B C)))
