
%% VALIDASI NUMERIK MODEL ROTASI BLDC
% Model:
% J*domega/dt = tau_m - kQ*omega^2

clear;
clc;

%% 1. Parameter sistem
J = 1e-4;                  % kg.m^2
tau_m = 0.542705624;       % N.m
kQ = 1.266913754e-6;       % N.m.s^2

%% 2. Kondisi simulasi
t_start = 0;
t_end = 1;
N = 1001;

t = linspace(t_start, t_end, N)';
omega_initial = 0;

%% 3. Persamaan diferensial
model = @(t, omega) ...
    (tau_m - kQ * omega.^2) / J;

%% 4. Penyelesaian numerik menggunakan ode45
options = odeset( ...
    'RelTol', 1e-10, ...
    'AbsTol', 1e-12);

[t_num, omega_num] = ode45( ...
    model, t, omega_initial, options);

%% 5. Solusi analitik
omega_inf = sqrt(tau_m / kQ);
tc = J / sqrt(tau_m * kQ);

omega_analitik = omega_inf .* tanh(t_num ./ tc);

%% 6. Perhitungan percepatan sudut
alpha_num = (tau_m - kQ .* omega_num.^2) ./ J;

%% 7. Konversi ke RPM
rpm_num = omega_num .* 60 ./ (2*pi);

%% 8. Perhitungan galat terhadap solusi analitik
error_abs = abs(omega_num - omega_analitik);

RMSE = sqrt(mean((omega_num - omega_analitik).^2));
max_error = max(error_abs);

%% 9. Membuat tabel hasil
hasil = table( ...
    t_num, ...
    omega_num, ...
    omega_analitik, ...
    rpm_num, ...
    alpha_num, ...
    error_abs, ...
    'VariableNames', { ...
    'time_s', ...
    'omega_rad_s', ...
    'omega_analytic_rad_s', ...
    'rpm', ...
    'alpha_rad_s2', ...
    'absolute_error'});

%% 10. Ekspor hasil
writetable(hasil, 'hasil_matlab.csv');

%% 11. Menampilkan ringkasan
fprintf('\n=== HASIL SIMULASI MATLAB ===\n');
fprintf('Kecepatan tunak : %.6f rad/s\n', omega_inf);
fprintf('Kecepatan tunak : %.2f RPM\n', ...
    omega_inf * 60 / (2*pi));
fprintf('Waktu karakteristik : %.6f s\n', tc);
fprintf('RMSE analitik : %.12e rad/s\n', RMSE);
fprintf('Galat maksimum : %.12e rad/s\n', max_error);

fprintf('\nData tersimpan pada hasil_matlab.csv\n');
