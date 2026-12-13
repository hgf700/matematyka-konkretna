# x = 3 # True slope
# a = np.arange(-2,2,0.25)
# a = a.reshape(-1, 1)
# b = x*a + np.random.randn(*a.shape) # Add noise
# plt.plot(a, x*a, Color=’k’, LineWidth=2, label=’True line’)
# # True relationship
# plt.plot(a, b, ’x’, Color=’r’, MarkerSize = 10, label=’Noisy
# data’) # Noisy measurements
# # Compute least-squares approximation with the SVD
# U, S, VT = np.linalg.svd(a,full_matrices=False)
# xtilde = VT.T @ np.linalg.inv(np.diag(S)) @ U.T @ b
# # Leastsquare fit
# plt.plot(a,xtilde * a,’--’,Color=’b’,LineWidth=4, label=’
# Regression line’)
# # Alternative formulations of least squares
# xtilde1 = VT.T @ np.linalg.inv(np.diag(S)) @ U.T @ b
# xtilde2 = np.linalg.pinv(a) @ b





# # Load dataset
# A = np.loadtxt(os.path.join(’..’,’DATA’,’hald_ingredients.
# csv’),delimiter=’,’)
# b = np.loadtxt(os.path.join(’..’,’DATA’,’hald_heat.csv’),
# delimiter=’,’)
# # Solve Ax=b using SVD
# U, S, VT = np.linalg.svd(A,full_matrices=0)
# x = VT.T @ np.linalg.inv(np.diag(S)) @ U.T @ b
# plt.plot(b, Color=’k’, LineWidth=2, label=’Heat Data’)
# plt.plot(A@x, ’-o’, Color=’r’, label=’Regression’)
# x = np.linalg.pinv(A)*b # Alternative
