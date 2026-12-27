% =============================================================================
% TATTO-02 — LM555 Independent Cross-Validation (Core MATLAB R2026b, ode45)
% No extra toolboxes required. Solves identical 4 parameter sets, V_CE,sat
% sweep, and CTRL modulation sweep using event-driven ode45, then verifies
% max_rel_diff_vs_python < 1e-6 against simulations/python/results_metrics.json.
% =============================================================================

function validate_lm555_agnostic()
    script_dir = fileparts(mfilename('fullpath'));
    proj_root  = fileparts(fileparts(script_dir));
    py_json    = fullfile(proj_root, 'simulations', 'python', 'results_metrics.json');
    out_json   = fullfile(script_dir, 'results_metrics_matlab.json');

    ln2 = log(2.0);
    ln3 = log(3.0);

    sets = {
        struct('id', 'SET1_STD',  'Vcc',  5.0, 'Ra', 1.0e4, 'Rb', 1.0e4, 'C', 1.0e-7), ...
        struct('id', 'SET2_FAST', 'Vcc',  9.0, 'Ra', 1.0e3, 'Rb', 2.2e3, 'C', 1.0e-8), ...
        struct('id', 'SET3_ASYM', 'Vcc', 12.0, 'Ra', 4.7e4, 'Rb', 4.7e3, 'C', 1.0e-6), ...
        struct('id', 'SET4_SLOW', 'Vcc', 15.0, 'Ra', 1.0e5, 'Rb', 6.8e4, 'C', 1.0e-5)
    };

    py_data = jsondecode(fileread(py_json));

    n_sets = numel(sets);
    ml_sets = repmat(struct(), n_sets, 1);
    max_rel_diff = 0.0;

    for k = 1:n_sets
        p = sets{k};
        v_th     = (2.0 / 3.0) * p.Vcc;
        v_tr     = (1.0 / 3.0) * p.Vcc;
        tau_mono = p.Ra * p.C;
        tau_ch   = (p.Ra + p.Rb) * p.C;
        tau_dis  = p.Rb * p.C;

        t_mono_num = solve_rc_event(0.0,  p.Vcc, tau_mono, v_th, +1, 5.0 * tau_mono);
        t_h_num    = solve_rc_event(v_tr, p.Vcc, tau_ch,   v_th, +1, 5.0 * tau_ch);
        t_l_num    = solve_rc_event(v_th, 0.0,   tau_dis,  v_tr, -1, 5.0 * tau_dis);

        t_per_num = t_h_num + t_l_num;
        freq_num  = 1.0 / t_per_num;
        duty_num  = t_h_num / t_per_num;

        py_row = py_data.parameter_sets(k);
        d_mono = abs(t_mono_num - py_row.T_mono_num) / py_row.T_mono_num;
        d_h    = abs(t_h_num    - py_row.t_H_num)    / py_row.t_H_num;
        d_l    = abs(t_l_num    - py_row.t_L_num)    / py_row.t_L_num;
        d_freq = abs(freq_num   - py_row.freq_num)   / py_row.freq_num;
        d_duty = abs(duty_num   - py_row.duty_num)   / py_row.duty_num;
        max_rel_diff = max([max_rel_diff, d_mono, d_h, d_l, d_freq, d_duty]);

        ml_sets(k).id            = p.id;
        ml_sets(k).Vcc           = p.Vcc;
        ml_sets(k).Ra            = p.Ra;
        ml_sets(k).Rb            = p.Rb;
        ml_sets(k).C             = p.C;
        ml_sets(k).T_mono_num    = t_mono_num;
        ml_sets(k).norm_mono     = t_mono_num / tau_mono;
        ml_sets(k).rel_err_mono  = abs(t_mono_num - tau_mono * ln3) / (tau_mono * ln3);
        ml_sets(k).t_H_num       = t_h_num;
        ml_sets(k).norm_H        = t_h_num / tau_ch;
        ml_sets(k).rel_err_H     = abs(t_h_num - tau_ch * ln2) / (tau_ch * ln2);
        ml_sets(k).t_L_num       = t_l_num;
        ml_sets(k).norm_L        = t_l_num / tau_dis;
        ml_sets(k).rel_err_L     = abs(t_l_num - tau_dis * ln2) / (tau_dis * ln2);
        ml_sets(k).freq_num      = freq_num;
        ml_sets(k).duty_num      = duty_num;
        ml_sets(k).rel_diff_py_max = max([d_mono, d_h, d_l, d_freq, d_duty]);
    end

    % V_CE,sat perturbation sweep on SET1_STD
    p0 = sets{1};
    v_th0 = (2.0 / 3.0) * p0.Vcc;
    v_tr0 = (1.0 / 3.0) * p0.Vcc;
    tau_dis0 = p0.Rb * p0.C;
    vsat_vals = [0.0, 0.05, 0.1, 0.2, 0.3, 0.5];
    vsat_out = repmat(struct(), numel(vsat_vals), 1);
    for j = 1:numel(vsat_vals)
        vs = vsat_vals(j);
        tl_m = solve_rc_event(v_th0, vs, tau_dis0, v_tr0, -1, 10.0 * tau_dis0);
        py_v = py_data.vce_sat_sweep_set1(j);
        dv = abs(tl_m - py_v.t_L_num) / py_v.t_L_num;
        max_rel_diff = max(max_rel_diff, dv);
        vsat_out(j).V_CE_sat = vs;
        vsat_out(j).t_L_num  = tl_m;
        vsat_out(j).rel_diff_vs_python = dv;
    end

    % CTRL pin modulation sweep on SET1_STD
    tau_ch0 = (p0.Ra + p0.Rb) * p0.C;
    alphas = [0.40, 0.50, 2.0/3.0, 0.75, 0.85];
    ctrl_out = repmat(struct(), numel(alphas), 1);
    for j = 1:numel(alphas)
        vc = alphas(j) * p0.Vcc;
        th_m = solve_rc_event(0.5 * vc, p0.Vcc, tau_ch0,  vc,       +1, 10.0 * tau_ch0);
        tl_m = solve_rc_event(vc,       0.0,    tau_dis0, 0.5 * vc, -1, 10.0 * tau_dis0);
        py_c = py_data.ctrl_modulation_sweep_set1(j);
        dh = abs(th_m - py_c.t_H_num) / py_c.t_H_num;
        dl = abs(tl_m - py_c.t_L_num) / py_c.t_L_num;
        max_rel_diff = max([max_rel_diff, dh, dl]);
        ctrl_out(j).alpha_ctrl = alphas(j);
        ctrl_out(j).V_CTRL = vc;
        ctrl_out(j).t_H_num = th_m;
        ctrl_out(j).t_L_num = tl_m;
        ctrl_out(j).rel_diff_H_vs_python = dh;
        ctrl_out(j).rel_diff_L_vs_python = dl;
    end

    result = struct();
    result.project = 'TATTO-02';
    result.solver = 'MATLAB R2026b ode45 (RelTol=1e-11, AbsTol=1e-13, terminal events)';
    result.matlab_version = version;
    result.parameter_sets = ml_sets;
    result.vce_sat_sweep_set1 = vsat_out;
    result.ctrl_modulation_sweep_set1 = ctrl_out;
    result.max_rel_diff_vs_python = max_rel_diff;
    result.cross_validation_pass = (max_rel_diff < 1e-6);

    fid = fopen(out_json, 'w', 'n', 'UTF-8');
    if fid < 0
        error('Cannot open output JSON: %s', out_json);
    end
    fprintf(fid, '%s\n', jsonencode(result, 'PrettyPrint', true));
    fclose(fid);

    fprintf('=== TATTO-02 MATLAB R2026b VALIDATION COMPLETE ===\n');
    fprintf('max_rel_diff_vs_python = %.3e\n', max_rel_diff);
    assert(max_rel_diff < 1e-6, 'Cross-validation failed: diff >= 1e-6');
    fprintf('Saved: %s\n', out_json);
end

function t_hit = solve_rc_event(v0, v_inf, tau, v_target, dir_flag, t_max)
    ode_fun = @(~, v) (v_inf - v) / tau;
    ev_fun  = @(~, v) deal_event(v - v_target, dir_flag);
    opts = odeset('Events', ev_fun, 'RelTol', 1e-11, 'AbsTol', 1e-13, 'MaxStep', tau / 50.0);
    [~, ~, te, ~, ~] = ode45(ode_fun, [0.0, t_max], v0, opts);
    if isempty(te)
        error('Event not reached for v0=%g, v_inf=%g, target=%g', v0, v_inf, v_target);
    end
    t_hit = te(1);
end

function [value, isterminal, direction] = deal_event(val, dir_flag)
    value = val;
    isterminal = 1;
    direction = dir_flag;
end
